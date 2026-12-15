#!/usr/bin/env python3
"""realpen: what a real pen does on real paper. Every drawing or writing job sends its strokes through here.

The caller gives paths and an intended force in newtons. The caller cannot set line width. Width, darkness, stroke ends,
wobble, speed, grain, blobs and streaks all come from the pen, the hand and the paper. Facts and sources are in SPEC.md.

    from realpen import Sheet
    s = Sheet(210, 297, pen='ballpoint_medium', seed=7)
    s.stroke([(20, 20), (60, 24), (90, 60)], force=1.2)
    s.finish(); s.save_pdf('out.pdf'); print(s.report())

Other languages can dump JSON and call:  realpen.py plan.json out.pdf
plan.json = {"pen": "ballpoint_medium", "page_mm": [210, 297], "strokes": [{"p": [[x, y], ...], "force": 1.2, "pause_s": 0.3}]}
"""
import json, math, sys
from dataclasses import dataclass
import numpy as np, cv2
from PIL import Image

@dataclass(frozen=True)
class Pen:
    name: str
    ball_mm: float
    track_mm: float          # width of the ink track once the ball is in full contact
    F_sat: float = .6        # N, force at which the contact patch reaches full track width
    width_gain: float = .15  # extra width at F_ref, capped from the measured reference
    F_ref: float = 3.0       # N
    F_c: float = .5         # N, force at which 63 % of the paper surface under the ball takes ink (fitted to the reference photo)
    gamma: float = 1.7
    striation_p: float = .35 # chance that one stroke carries visible uninked streaks
    goop_mm: float = 150.    # mean path written between blobs, as grime builds around the socket and drops off at a sharp turn
    dry_tau_s: float = 30.   # s, pause length that makes a dry start likely
    bleed_mm: float = 0.     # lateral spread of wet ink into the paper
    v_gap: float = 700.      # mm/s, speed where the ink film starts to break up
    pool: float = 0.         # extra ink where the ball moves slowly or stands still (0 = off, the old behaviour)
    v_pool: float = 40.      # mm/s, speed below which the extra ink shows
    liquid: bool = False     # liquid-ink rollerball: ink soaks the paper, so a line has a solid body and smooth edges, no paper grain
    spread_mm: float = 0.    # capillary spread of liquid ink into the paper, per side, at speed v_spread (0 = off, the old pixel blur and bleed)
    v_spread: float = 45.    # mm/s; spread goes as sqrt(contact time) = sqrt(v_spread / v), Washburn 1921
    spread_max: float = .08  # mm per side, so slow stroke ends do not turn into blobs

    def width(self, F):
        F = np.maximum(F, 0)
        return self.track_mm * np.minimum(1, (F / self.F_sat) ** (1 / 3)) * (1 + self.width_gain * np.clip((F - self.F_sat) / (self.F_ref - self.F_sat), 0, 1))

    def deposit(self, F, v):
        return (1 - np.exp(-(np.maximum(F, 0) / self.F_c) ** self.gamma)) / (1 + (v / self.v_gap) ** 2)

PENS = {
    'ballpoint_medium': Pen('ballpoint_medium', 1.0, .36),
    'ballpoint_fine': Pen('ballpoint_fine', .7, .30),
    'gel_07': Pen('gel_07', .7, .39, F_c=.25, gamma=1., striation_p=.02, goop_mm=2000., dry_tau_s=300., bleed_mm=.008, width_gain=.1),
    'gel_05': Pen('gel_05', .5, .30, F_c=.25, gamma=1., striation_p=.02, goop_mm=2000., dry_tau_s=300., bleed_mm=.008, width_gain=.1),
    'ballpoint_wet': Pen('ballpoint_wet', 1.0, .40, pool=.9, v_pool=35., bleed_mm=.02, goop_mm=40.),   # a cheap ballpoint: ink pools when slow, blobs at landing and lift-off
    'liquid_07': Pen('liquid_07', .7, .34, F_c=.15, gamma=1., striation_p=0., goop_mm=5000., dry_tau_s=120., bleed_mm=.025, width_gain=.1, pool=.7, v_pool=40.),   # liquid ink: smooth, soaks in, pools and feathers where slow
    'rollerball_05': Pen('rollerball_05', .5, .30, F_c=.15, gamma=1., striation_p=.0, goop_mm=5000., dry_tau_s=120., bleed_mm=.03, width_gain=.1),
}

@dataclass(frozen=True)
class Hand:
    v0: float = 45.            # mean speed of a 1 mm stroke, mm/s; with v_exp gives about 88 mm/s at stroke lengths in a signature
    t_min_s: float = .08       # a stroke takes at least this long, even when it is very short
    v_exp: float = .45
    v_max: float = 450.        # mm/s
    tau_on_s: float = .018     # force rise after landing
    tau_off_s: float = .022    # force fall before lift-off
    tremor_hz: tuple = (8., 12.)
    tremor_mm: float = .018    # no published amplitude found, kept below the line width
    wander_hz: tuple = (2., 4.)
    wander_mm: float = .04
    wander_per_mm: float = .003
    force_cv: float = .12
    tilt_deg: float = 62.4     # recorded for the report, a symmetric ball gives the same track at normal tilt
    tilt_sd: float = 7.52

def size_force_factor(span_mm):
    """Force rises with the size of the movement (Xin et al. 2012: y = 161.9 ln(i) + 459.1, 1023 units = 4 N). Only the ratio is used,
    because their surface was a glass tablet. Below their smallest size (1.67 cm) this is an extrapolation."""
    cm = span_mm / 10
    if cm >= 1.67: return (.633 * math.log(1 + math.log2(cm / 1.67)) + 1.795) / 1.795
    return 1 - .1 * (1 - cm / 1.67)

def paper_tile(ppm, rng, n=2048):
    """Paper surface as a fibre network: oriented streaks at fibre width and length, plus slow flocs. Returned as uniform 0-255."""
    fib = max(1, int(round(.022 * ppm)))
    white = rng.normal(size=(n, n)).astype(np.float32); out = np.full((n, n), -1e9, np.float32)
    for th in np.linspace(0, np.pi, 8, endpoint=False):
        ln = int(.45 * ppm) | 1; k = np.zeros((ln, ln), np.float32); c = ln // 2
        cv2.line(k, (int(c - c * math.cos(th)), int(c - c * math.sin(th))), (int(c + c * math.cos(th)), int(c + c * math.sin(th))), 1., fib)
        out = np.maximum(out, cv2.filter2D(white, -1, k / np.sqrt((k ** 2).sum()), borderType=cv2.BORDER_REFLECT))
    out = (out - out.mean()) / out.std()
    floc = cv2.GaussianBlur(rng.normal(size=(n, n)).astype(np.float32), (0, 0), 1.2 * ppm, borderType=cv2.BORDER_REFLECT); floc /= floc.std()
    fine = cv2.GaussianBlur(rng.normal(size=(n, n)).astype(np.float32), (0, 0), .7); fine /= fine.std()
    h = .55 * out + .15 * floc + fine
    order = np.argsort(h, axis=None); r = np.empty(n * n, np.uint8); r[order] = (np.arange(n * n) * 256 // (n * n)).astype(np.uint8)
    return r.reshape(n, n)

class Sheet:
    def __init__(self, w_mm=210., h_mm=297., pen='ballpoint_medium', hand=None, seed=7, dpi=1200):
        self.pen = PENS[pen] if isinstance(pen, str) else pen
        self.hand = hand or Hand(); self.rng = np.random.default_rng(seed); self.dpi = dpi; self.ppm = dpi / 25.4
        self.W, self.H = int(round(w_mm * self.ppm)), int(round(h_mm * self.ppm))
        self.A = np.zeros((self.H, self.W), np.uint8)    # ink laid so far, 127 = one full-contact pass
        self.ink_mask = None; self.prev_stria = None; self.grime = 0.; self.goop_at = self.rng.exponential(self.pen.goop_mm)
        self.n = 0; self.path_mm = 0.; self.time_s = 0.; self.tight = 0; self.dots = 0; self.dry = 0; self.goops = 0; self.striated = 0; self.force_sum = 0.

    # ------------------------------------------------------------ one stroke
    def stroke(self, pts, force=1.2, pause_s=.3, taper_mm=0., taper_min=.32, speed=None):
        """force: newtons, one number, or one per point (a robot or a recorded pen). speed: mm/s held constant (a robot), else the hand model."""
        pen, hand, rng = self.pen, self.hand, self.rng
        p = np.asarray(pts, float); prof = None if np.ndim(force) == 0 else np.asarray(force, float)
        if len(p) > 1:
            keep = np.r_[True, np.hypot(*np.diff(p, axis=0).T) > 1e-6]; p = p[keep]
            if prof is not None: prof = prof[keep]
        force = (float(force) if prof is None else float(prof.max())) * rng.lognormal(0, .06)
        self.force_sum += force; self.time_s += pause_s; self.n += 1
        if len(p) < 2 or np.hypot(*np.diff(p, axis=0).T).sum() < .3 * pen.track_mm:      # the ball just touches: a dot, never smaller than the contact patch
            m_ = 1 + pen.pool * rng.uniform(0, .8)
            if pen.spread_mm: m_ *= 1 + 2 * pen.spread_max / max(float(pen.width(force)), 1e-3)   # a resting ball soaks longer than a moving one: a tap spreads to about the line width
            self.dots += 1; self._dot(p[0], force, m_); return
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; L = s[-1]
        ds = min(.1, L / 8); m = max(8, int(L / ds) + 1)
        q = np.linspace(0, L, m); P = np.c_[np.interp(q, s, p[:, 0]), np.interp(q, s, p[:, 1])]; ds = q[1] - q[0]
        k_ = max(1, int(.3 / ds)); Pm = cv2.blur(P.reshape(-1, 1, 2).astype(np.float64), (1, 2 * k_ + 1), borderType=cv2.BORDER_REPLICATE).reshape(-1, 2) if m > 2 * k_ + 1 else P
        Tan = np.gradient(Pm, axis=0); Tan /= np.maximum(np.hypot(Tan[:, 0], Tan[:, 1]), 1e-9)[:, None]
        Nor = np.c_[-Tan[:, 1], Tan[:, 0]]
        dT = np.gradient(Tan, axis=0) / ds; signed = Tan[:, 0] * dT[:, 1] - Tan[:, 1] * dT[:, 0]; kappa = np.abs(signed)
        # speed: 2/3 power law inside a bell between landing and lift-off, scaled to stroke length
        vbar = min(hand.v_max * .8, hand.v0 * L ** hand.v_exp, L / hand.t_min_s)
        v = (kappa + .02) ** (-1 / 3); v = v / v.mean() * vbar
        u = q / L; v = v * (np.sin(np.pi * np.clip(u, 0, 1) ** .85) ** .6 + .18); v = np.clip(v / max(v.mean() / vbar, 1e-6), 2., hand.v_max)
        if speed: v = np.full_like(v, float(speed))
        dt = ds / v; t = np.r_[0, np.cumsum(dt[:-1])]; T = t[-1] + dt[-1]
        self.path_mm += L; self.time_s += T; self.grime += L
        # force follows time, so a fast stroke tapers over a longer distance than a slow one
        slow = sum(rng.normal() * np.sin(2 * np.pi * f * t + rng.uniform(0, 6.3)) for f in rng.uniform(1.5, 5, 3)) / 1.7
        span = float(np.hypot(*(Pm.max(0) - Pm.min(0))))
        F = (force if prof is None else force * np.interp(q, s, prof) / max(prof.max(), 1e-9)) * size_force_factor(span) * (1 - np.exp(-t / hand.tau_on_s)) * (1 - np.exp(-(T - t) / hand.tau_off_s)) * np.clip(1 + hand.force_cv * slow, .5, 1.6)
        # hand: tremor and slow corrections live in time, so slow lines shake tighter
        amp_t = hand.tremor_mm * (1 + 2 * np.exp(-v / 40))
        off = amp_t * sum(np.sin(2 * np.pi * f * t + rng.uniform(0, 6.3)) for f in rng.uniform(*hand.tremor_hz, 2)) / 1.4
        amp_w = hand.wander_mm + hand.wander_per_mm * L
        off = off + amp_w * sum(np.sin(2 * np.pi * f * t + rng.uniform(0, 6.3)) for f in rng.uniform(*hand.wander_hz, 2)) / 1.4
        off = off * np.minimum(1, np.minimum(q, L - q) / 1.5 + .25)
        Pw = P + Nor * off[:, None]
        w, a = pen.width(F), pen.deposit(F, v)
        if pen.spread_mm: w = w + 2 * np.minimum(pen.spread_mm * np.sqrt(pen.v_spread / np.maximum(v, 1.)), pen.spread_max)   # slower: longer contact, wider soak
        if taper_mm:   # a flicked stroke: the line narrows over the last few mm at each end, down to about a third of full width (assumed shape)
            tl = min(taper_mm, L / 2.2); w = w * (taper_min + (1 - taper_min) * np.clip(np.minimum(q, L - q) / tl, 0, 1) ** .8)
        if pen.pool:   # the slower the ball rolls, the more ink it leaves: wider and darker
            k = np.exp(-v / pen.v_pool); w = w * (1 + pen.pool * k); a = a * (1 + pen.pool * k)
        # dry start: ink has dried on the ball during a pause, the line opens with a void or flaky deposit
        if rng.random() < 1 - math.exp(-pause_s / pen.dry_tau_s):
            n_ = min(m - 1, int(rng.uniform(.3, 1.5) / ds)); a[:n_] *= np.linspace(.05, 1, n_) ** 1.5; self.dry += 1
        # goop: excess ink from the ball exterior lands just after a sharp change of direction
        lag = max(1, int(.5 / ds))
        if m > 2 * lag + 2:
            cosang = (Tan[:-2 * lag] * Tan[2 * lag:]).sum(1); ang = np.arccos(np.clip(cosang, -1, 1)); hits = np.flatnonzero((ang[1:-1] > ang[:-2]) & (ang[1:-1] >= ang[2:]) & (ang[1:-1] > math.radians(50))) + 1
            for h in hits:
                if self.grime > self.goop_at:
                    j = h + 2 * lag + int(rng.uniform(.1, .5) / ds); n_ = int(rng.uniform(.25, .8) / ds)
                    if j < m:
                        e = min(m, j + n_); w[j:e] *= rng.uniform(1.15, 1.45); a[j:e] = np.maximum(a[j:e], 1.); self.goops += 1
                        self.grime = 0.; self.goop_at = rng.exponential(pen.goop_mm)
        if ((1 / np.maximum(kappa, 1e-6)) < w * .5).mean() > .1: self.tight += 1
        self._raster(Pw, Nor, w, a, signed, q, ds, L)
        if pen.pool:   # the ball stands still a moment on landing and before lift-off: a blob
            for c, chance in ((Pw[0], .7), (Pw[-1], .45)):
                if rng.random() < chance * pen.pool: self._dot(c, force, 1 + pen.pool * rng.uniform(.3, 1.))

    def _dot(self, c, force, grow=1.):
        F = np.array([force]); r = float(self.pen.width(F)[0]) * .5 * self.rng.uniform(.8, 1.05) * grow
        x, y = c[0] * self.ppm, c[1] * self.ppm; R = int(r * self.ppm) + 3; x0, y0 = int(x) - R, int(y) - R
        if x0 < 0 or y0 < 0 or x0 + 2 * R >= self.W or y0 + 2 * R >= self.H: return
        patch = np.zeros((2 * R, 2 * R), np.uint8)
        cv2.circle(patch, (int((x - x0) * 8), int((y - y0) * 8)), int(r * self.ppm * 8), int(127 * float(self.pen.deposit(F, np.zeros(1))[0])), -1, cv2.LINE_8, 3)
        self.A[y0:y0 + 2 * R, x0:x0 + 2 * R] = cv2.add(self.A[y0:y0 + 2 * R, x0:x0 + 2 * R], patch)

    def _raster(self, P, Nor, w, a, signed, q, ds, L):
        pen, rng = self.pen, self.rng; ppm = self.ppm
        pad = int(pen.track_mm * 1.6 * ppm) + 4
        px = P * ppm; x0, y0 = (px.min(0) - pad).astype(int); x1, y1 = (px.max(0) + pad).astype(int)
        x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(self.W, x1), min(self.H, y1)
        if x1 <= x0 or y1 <= y0: return
        fx = ((px - [x0, y0]) * 8).astype(np.int32)
        patch = np.zeros((y1 - y0, x1 - x0), np.uint8)
        lev = (np.clip(np.rint(a * 127), 0, 127).astype(int) // 3) * 3; wpx = np.maximum(np.rint(w * ppm), 1).astype(int)
        key = lev * 1000 + wpx; cut = np.flatnonzero(np.diff(key)) + 1
        for s_, e_ in zip(np.r_[0, cut], np.r_[cut, len(key)]):
            if lev[s_] == 0: continue
            seg = fx[max(0, s_ - 1):e_ + 1]
            if len(seg) >= 2: cv2.polylines(patch, [seg], False, int(lev[s_]), int(wpx[s_]), cv2.LINE_8, 3)
        # striations: fine uninked streaks along the line, from debris on the ball housing. They differ from stroke to stroke.
        stria = []
        thick = max(1, int(round(.035 * ppm))); m = len(q)
        turn = np.cumsum(signed) * ds; turn = turn / max(np.abs(turn).max(), 1.)
        if L > 1.5 and rng.random() < pen.striation_p:
            self.striated += 1
            for _ in range(int(rng.choice([1, 1, 2, 3]))):
                u = np.clip(rng.uniform(-.38, .38) + .3 * turn, -.46, .46)     # on a curve the streak moves from the inside edge to the outside
                i0 = int(rng.uniform(0, .5) * m); i1 = i0 + int(rng.uniform(.3, 1) * m); stria.append(float(u[0]))
                Q = ((px + Nor * (u * w * ppm)[:, None] - [x0, y0]) * 8).astype(np.int32)[i0:i1]
                if len(Q) > 3: cv2.polylines(patch, [Q], False, 0, thick, cv2.LINE_8, 3)
        # memory effect: the previous stroke's streaks print at the start of this one
        if self.prev_stria and rng.random() < .5:
            n_ = min(m, int(rng.uniform(1, 2.5) / ds))
            for u0 in self.prev_stria:
                Q = ((px[:n_] + Nor[:n_] * (u0 * w[:n_] * ppm)[:, None] - [x0, y0]) * 8).astype(np.int32)
                if len(Q) > 2: cv2.polylines(patch, [Q], False, 0, thick, cv2.LINE_8, 3)
        self.prev_stria = stria or self.prev_stria
        roi = self.A[y0:y1, x0:x1]; self.A[y0:y1, x0:x1] = cv2.add(roi, patch)

    # ------------------------------------------------------------ paper
    def finish(self, tile_n=2048, tile_origin_mm=(0., 0.), feather_var=0.):
        """Ink lands where the paper surface meets the ball. Light force touches only the high fibres, so a light line stays wide and turns grainy.
        tile_n: paper patch size in px. The patch repeats (mirrored), so make it cover the drawing to avoid repeated edge patterns.
        tile_origin_mm: where a patch starts, so one patch covers the drawing. feather_var > 0: edges are mostly tight, with a few
        random patches where ink spreads (1 + feather_var) times further. Assumed behaviour, not measured."""
        n = tile_n; t = paper_tile(self.ppm, self.rng, n)
        ny, nx = self.H // n + 1, self.W // n + 1
        row = [np.hstack([t if i % 2 == 0 else t[:, ::-1] for i in range(nx)])[:, :self.W]]
        H_ = np.vstack([row[0] if j % 2 == 0 else row[0][::-1] for j in range(ny)])[:self.H]
        if any(tile_origin_mm): H_ = np.roll(H_, (int(tile_origin_mm[1] * self.ppm), int(tile_origin_mm[0] * self.ppm)), (0, 1))
        sigma = max(.6, .012 * self.ppm) if self.pen.spread_mm else max(.8, .9 + self.pen.bleed_mm * self.ppm)   # spread model: the width is already in the stroke, blur only smooths edges (in mm, not px)
        soft = cv2.GaussianBlur(self.A, (0, 0), sigma)
        if feather_var:
            tight = cv2.GaussianBlur(self.A, (0, 0), max(.6, .6 * sigma)); wide = cv2.GaussianBlur(self.A, (0, 0), sigma * (1 + feather_var))
            cell = int(self.ppm * 1.5); low = self.rng.normal(size=(self.H // cell + 1, self.W // cell + 1)).astype(np.float32)
            low = cv2.GaussianBlur(low, (0, 0), 2.); low /= low.std()
            w8 = cv2.resize((np.clip((low - 1.) / 1.2, 0, 1) * 255).astype(np.uint8), (self.W, self.H), interpolation=cv2.INTER_LINEAR)
            soft = tight; m = w8 > 0; wm = w8[m].astype(np.uint16)       # about 1 in 6 of the sheet gets the wider spread
            soft[m] = ((tight[m] * (255 - wm) + wide[m] * wm) // 255).astype(np.uint8); del wide
        cov = np.minimum(soft.astype(np.uint16) * 9 // 4, 255).astype(np.uint8)      # paste ink closes the small pores once contact is near full
        self.ink_mask = (soft > 40) if self.pen.spread_mm else (cov > 70 if self.pen.liquid else cov > H_)   # liquid ink: one soak threshold, no fibre speckle
        self.over = float((self.A >= 250).sum()) / max(1, int((self.A > 0).sum()))
        self.A = None

    def grey(self, dpi):
        s = dpi / self.dpi
        return cv2.resize((~self.ink_mask).astype(np.uint8) * 255, (int(self.W * s), int(self.H * s)), interpolation=cv2.INTER_AREA)

    def crop(self, x0, y0, x1, y1, dpi=None):
        """Crop in mm. dpi=None keeps the full internal resolution."""
        k = self.ppm; c = self.ink_mask[int(y0 * k):int(y1 * k), int(x0 * k):int(x1 * k)]; g = (~c).astype(np.uint8) * 255
        if dpi: g = cv2.resize(g, None, fx=dpi / self.dpi, fy=dpi / self.dpi, interpolation=cv2.INTER_AREA)
        return g

    def save_pdf(self, path, dpi=600):
        """One-bit page at the printer's native resolution, so the printer adds no halftone screen of its own."""
        g = self.grey(dpi); bw = Image.fromarray((g > 127).astype(np.uint8) * 255).convert('1', dither=Image.Dither.NONE)
        bw.save(path, 'PDF', resolution=float(dpi))

    def margins_mm(self):
        ys = np.flatnonzero(self.ink_mask.any(1)); xs = np.flatnonzero(self.ink_mask.any(0)); k = self.ppm
        return dict(left=xs[0] / k, right=(self.W - 1 - xs[-1]) / k, top=ys[0] / k, bottom=(self.H - 1 - ys[-1]) / k)

    def report(self):
        n = max(self.n, 1); mt = self.margins_mm() if self.ink_mask is not None else {}
        return dict(pen=self.pen.name, track_mm=self.pen.track_mm, strokes=self.n, ink_path_m=round(self.path_mm / 1000, 1), hand_minutes=round(self.time_s / 60, 1),
                    mean_speed_mm_s=round(self.path_mm / max(self.time_s, 1e-6), 1), mean_force_N=round(self.force_sum / n, 2), dots=self.dots, dry_starts=self.dry, goops=self.goops,
                    striated_strokes=self.striated, too_tight_strokes=self.tight, over_inked_share=round(getattr(self, 'over', 0.), 3), margins_mm={k: round(v, 1) for k, v in mt.items()})

# ---------------------------------------------------------------- measuring lines, the same way for a photo and for our own page
def line_stats(g, seed=1, npts=9000):
    """Width (FWHM, px) and darkness above local paper along ridge points of the lines in a grey image."""
    from scipy.ndimage import gaussian_filter as gf, map_coordinates as mc
    g = g.astype(np.float32); H, W = g.shape
    paper = gf(cv2.dilate(g, np.ones((15, 15), np.uint8)), 6); d = np.clip(paper - g, 0, None); D = gf(d, 1.)
    dx, dy = np.gradient(D); dyy, dxy = np.gradient(dx); _, dxx = np.gradient(dy)
    l2 = (dxx + dyy) / 2 - np.sqrt(((dxx - dyy) / 2) ** 2 + dxy ** 2)
    ys, xs = np.nonzero((l2 < -1.2) & (D > 22)); rng = np.random.default_rng(seed)
    if not len(xs): return None
    pick = rng.choice(len(xs), min(npts, len(xs)), replace=False); W_, Dp = [], []; ts = np.arange(-7, 7.01, .25); c = len(ts) // 2
    for i in pick:
        x, y = xs[i], ys[i]
        if x < 8 or y < 8 or x > W - 9 or y > H - 9: continue
        an = .5 * np.arctan2(2 * dxy[y, x], dxx[y, x] - dyy[y, x]) + np.pi / 2; nx, ny = np.cos(an), np.sin(an)
        pr = mc(d, [y + ts * ny, x + ts * nx], order=1); j = c - 4 + np.argmax(pr[c - 4:c + 5]); pk = pr[j]
        base = np.median(np.r_[pr[:6], pr[-6:]]); h = pk - base
        if pk < 25 or h < 20: continue
        l = j
        while l > 0 and pr[l] > base + h / 2: l -= 1
        r = j
        while r < len(ts) - 1 and pr[r] > base + h / 2: r += 1
        if l == 0 or r == len(ts) - 1: continue
        W_.append((r - l) * .25); Dp.append(pk)
    return np.array(W_), np.array(Dp), float(np.median(paper))

def main():
    plan = json.load(open(sys.argv[1])); w, h = plan.get('page_mm', [210, 297])
    s = Sheet(w, h, pen=plan.get('pen', 'ballpoint_medium'), seed=plan.get('seed', 7))
    for st in plan['strokes']: s.stroke(st['p'], force=st.get('force', 1.2), pause_s=st.get('pause_s', .3))
    s.finish(); s.save_pdf(sys.argv[2]); print(json.dumps(s.report()))

if __name__ == '__main__': main()
