#!/usr/bin/env python3
"""One writing setup, every factor derived from a few physical facts, so page size, letter size, pen and ink stay consistent.

The caller sets the facts (paper, writing area, letter size or letters per line, pen, writer). Everything else follows from
laws that are measured or sourced, never set by hand: a 0.36 mm ballpoint track stays 0.36 mm whether the letters are 2 mm or
6 mm tall, so the pen-to-letter ratio is a result, not a knob. Big writing is faster (isochrony) and presses harder (Xin 2012),
so it pools less and blots more often per page. Status of each law: [measured] here, [source] with a reference, [assumed].

    from writing_setup import setup
    S = setup(paper='A5', x_height_mm=2.6, pen='liquid_07', writer=dict(speed=1.0, neat=0.6, slope_deg=-0.8))
    S['factors']  -> 37 named numbers with units;  S['explain'] -> where each comes from
usage: python3 writing_setup.py   (prints A4 notes, A5 poem and whiteboard setups side by side)
"""
import math

PAPERS = {'A3': (297, 420), 'A4': (210, 297), 'A5': (148, 210), 'A6': (105, 148), 'letter': (216, 279), 'board': (1200, 900)}
# ball diameter, track width at full contact (mm), ink kind: these match realpen.PENS
PENS = {'ballpoint_medium': (1.0, .36, 'viscous'), 'ballpoint_fine': (.7, .30, 'viscous'), 'ballpoint_wet': (1.0, .40, 'viscous'),
        'gel_07': (.7, .39, 'gel'), 'gel_05': (.5, .30, 'gel'), 'rollerball_05': (.5, .30, 'fluid'), 'liquid_07': (.7, .34, 'fluid'),
        'marker': (2.0, 1.8, 'fluid')}

def setup(paper='A4', margins_mm=None, x_height_mm=None, letters_per_line=None, pen='ballpoint_medium', writer=None, dpi=300, script='latin'):
    w = dict(speed=1.0, pressure=1.0, neat=0.6, slope_deg=0.0, slant_deg=0.0, hand='right', tilt_deg=62.4, azimuth_deg=131.6)
    w.update(writer or {})
    W, H = PAPERS[paper] if isinstance(paper, str) else paper
    m = margins_mm or max(8.0, 0.045 * min(W, H))                              # [assumed] notes used 9.5 mm on A4 (4.5 % of width)
    area_w, area_h = W - 2 * m, H - 2 * m
    ball, track, ink = PENS[pen]
    F, E = {}, {}
    def put(k, v, unit, why): F[k] = (round(v, 4) if isinstance(v, float) else v, unit); E[k] = why

    # 1 to 6: page and letter size
    put('paper_w', W, 'mm', 'input'); put('paper_h', H, 'mm', 'input'); put('margin', m, 'mm', '4.5 % of the short side, at least 8 mm [assumed]')
    pitch = 0.96 if script == 'latin' else 1.1                                  # letter pitch incl. word gaps / x-height: about 60 letters per 1,900 px line at 33 px x-height on the notes pages [measured roughly], Arabic [assumed]
    if x_height_mm is None:
        lpl = letters_per_line or (55 if area_w > 150 else 32)
        x_height_mm = area_w / (lpl * pitch)
    xh = x_height_mm
    put('x_height', xh, 'mm', 'input, or from letters per line and the writing width')
    put('letters_per_line', area_w / (xh * pitch), 'letters', 'writing width / letter pitch')
    put('line_pitch', xh * (5.0 if script == 'latin' else 5.6), 'mm', 'notes: 165 px pitch at 33 px x-height = 5.0 [measured]. Arabic needs room for dots and descenders [assumed 5.6]')
    put('lines_per_page', int(area_h // F['line_pitch'][0]), 'lines', 'writing height / line pitch')

    # 7 to 14: movement (the hand), all scale with letter size
    stroke_mm = 3.5 * xh                                                         # ink path of one letter incl. ascenders and loops [assumed: about 3.5 x-heights]
    v = 45.0 * stroke_mm ** 0.45 * w['speed']                                    # realpen: v0 L^0.45, isochrony (Viviani and Terzuolo 1982) [source]
    put('stroke_speed', v, 'mm/s', 'mean speed of one letter stroke: 45 L^0.45 (isochrony: bigger letters are written faster, in about the same time)')
    put('letter_time', stroke_mm / v, 's', 'path / speed, nearly constant over sizes (isochrony)')
    put('tempo', 1 / (stroke_mm / v + 0.3), 'letters/s', 'with 0.3 s of lifts, travel and pauses per letter [assumed]. Check against adult writing speed (about 2 to 3 letters/s, source to find). Lux board measured 1.5 to 2.5')
    s_f = (0.633 * math.log(1 + math.log2(max(xh * 2.2 / 10, 1.67) / 1.67)) + 1.795) / 1.795 if xh * 2.2 / 10 >= 1.67 else 1 - 0.1 * (1 - xh * 2.2 / 10 / 1.67)
    force = 1.2 * s_f * w['pressure']
    put('force', force, 'N', 'base 1.2 N, rises with movement size (Xin et al. 2012) [source]')
    put('tremor', 0.018 * (1 + 2 * math.exp(-v / 40)), 'mm', '8 to 12 Hz, tighter on slow strokes (realpen) [assumed amplitude]')
    put('tremor_rel', F['tremor'][0] / xh, 'of x-height', 'tremor is fixed in mm, so it shows more on small writing')
    put('wander', 0.04 + 0.003 * stroke_mm, 'mm', '2 to 4 Hz (realpen) [assumed]')
    put('tilt', w['tilt_deg'], 'deg from paper', 'Xin et al. 2012: 62.4 deg, 95 % within 47 to 77 [source]')

    # 15 to 26: pen and ink on paper
    put('track', track, 'mm', 'physical ink track at full contact, independent of letter size')
    put('pen_to_xheight', track / xh, 'ratio', 'a result: notes 5.3 px / 33 px = 0.16 at 2.8 mm x-height with a 0.45 mm line [measured]')
    deposit = 1 - math.exp(-(force / (0.5 if ink == 'viscous' else 0.15)) ** (1.7 if ink == 'viscous' else 1.0))
    put('deposit', deposit, '0..1', 'realpen deposit law at that force (ballpoint to be refit to Franke: e-folding about 1.43 N)')
    pool = {'viscous': 0.0, 'gel': 0.3, 'fluid': 0.7}[ink] if pen not in ('ballpoint_wet',) else 0.9
    put('pooling', pool * math.exp(-v / 40), 'width gain', 'extra width where slow: p exp(-v/40). Faster big writing pools less')
    put('bleed', {'viscous': 0.0, 'gel': 0.008, 'fluid': 0.03}[ink], 'mm', 'lateral spread of wet ink into paper (realpen) [assumed]. Washburn flow explains why fluid ink spreads')
    put('grey_mean', {'viscous': 91.6, 'gel': 60.0, 'fluid': 30.6}[ink], 'grey level at 300 dpi', 'Franke and Rose 2004 Fig. 3 [source], gel [assumed]')
    path_per_page = F['letters_per_line'][0] * F['lines_per_page'][0] * stroke_mm
    put('ink_path_per_page', path_per_page, 'mm', 'letters x path per letter')
    put('blobs_per_page', path_per_page / {'viscous': 150, 'gel': 2000, 'fluid': 5000}[ink], 'blobs', 'one blob per goop distance of path (realpen goop_mm). The ballpoint value looks too high for a page: check against real scans [open question]')
    put('streak_chance', {'viscous': 0.35, 'gel': 0.02, 'fluid': 0.0}[ink], 'per stroke', 'uninked streaks (realpen) [assumed]')
    put('dry_start_chance', 1 - math.exp(-1.0 / {'viscous': 30, 'gel': 300, 'fluid': 120}[ink]), 'per 1 s pause', '1 - exp(-pause / tau_dry) (realpen)')
    put('ink_fade_per_page', min(0.18, path_per_page / 40000), 'darkness drop', 'ink running dry tied to ink laid, refilled when it drops below 82 % [assumed rate]')

    # 27 to 33: lines and page (the writer)
    put('line_slope_sd', 1.2 * (1.3 - w['neat']), 'deg', 'per line, around the writer slope [assumed]')
    put('line_slope_mean', w['slope_deg'], 'deg', 'writer habit: many lines drift the same way')
    put('line_bow', 0.012 * area_w * (1.3 - w['neat']), 'mm', 'notes: big bow 14 to 38 px on a 2000 px line in 30 % of lines [measured in code]')
    put('word_hop', 0.1 * xh, 'mm', 'each word above or below the line')
    put('margin_drift', 34 / 2480 * W, 'mm', 'Gaussian process, notes: 34 px on 2480 px, length scale 750 px [measured in code], scaled with the page')
    put('size_cv', 0.06 * (1.3 - w['neat']) / 0.7, 'of letter size', 'per word [assumed]')
    smear = 0.07 if (script == 'arabic') == (w['hand'] == 'right') else 0.02
    put('smear_chance', smear, 'per page', 'a right hand writing right to left (Arabic) drags over fresh ink, a left hand does in Latin [assumed rates]')

    # 34 to 37: scan
    put('dpi', dpi, 'dots/inch', 'input')
    put('pen_px', track / 25.4 * dpi, 'px', 'line width in scanned pixels')
    put('scan_blur', 0.75 * dpi / 300, 'px', 'optics about 200 dpi on a 300 dpi file (pendraw scan)')
    put('jpeg_quality', 83, '', 'office scanner default [assumed]')
    return dict(factors=F, explain=E, inputs=dict(paper=(W, H), pen=pen, writer=w, script=script))

if __name__ == '__main__':
    cases = [('A4 notes', dict(paper='A4', x_height_mm=2.8, pen='ballpoint_medium')),
             ('A5 poem', dict(paper='A5', x_height_mm=3.2, pen='liquid_07', script='arabic', writer=dict(neat=0.55, slope_deg=-0.8))),
             ('whiteboard', dict(paper='board', x_height_mm=30, pen='marker'))]
    out = [(n, setup(**k)) for n, k in cases]
    assert len(out[0][1]['factors']) == 37, len(out[0][1]['factors'])
    assert abs(out[0][1]['factors']['pen_to_xheight'][0] - 0.129) < 0.03 and 50 < out[0][1]['factors']['letters_per_line'][0] < 80          # 0.36 / 2.8, close to the notes' 0.16 with their 0.45 mm line
    assert out[2][1]['factors']['tremor_rel'][0] < out[0][1]['factors']['tremor_rel'][0]   # tremor shows less on big writing
    keys = list(out[0][1]['factors'])
    print(f"{'factor':22s}" + ''.join(f'{n:>18s}' for n, _ in out) + '  unit')
    for k in keys: print(f'{k:22s}' + ''.join(f'{str(s["factors"][k][0]):>18s}' for _, s in out) + f'  {out[0][1]["factors"][k][1]}')
