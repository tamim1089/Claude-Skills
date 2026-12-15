# Real pen facts behind realpen.py

Status of each number:
- **measured**: I measured it, or a cited study measured it.
- **source**: stated by a standard, retailer or report, not checked by me.
- **fitted**: chosen to match the reference photo.
- **assumed**: no source found. These are the first things to replace with a real test.

## The pen

| Fact | Value | Status | Source |
|---|---|---|---|
| Line width in the reference photo, median | about 0.35 mm, thin end 0.21 mm | measured, with 7.5 mm ruled-line spacing assumed | `measure_reference.py`, 6,257 points |
| Calibration of that measurement | a true 0.35 mm line reads as 0.42 to 0.46 mm, so the reference pen is closer to 0.3 mm | measured, `calib_blur.py` | a 0.7 mm ball by retailer listings |
| Width against darkness in that photo | correlation 0.16; median 2.25 to 2.75 px at every darkness | measured | same |
| Bic Cristal, 1.0 mm ball | line 0.32 to 0.4 mm | source, retailers disagree | [Hunt Office](https://huntoffice.co.uk/bic-cristal-ballpoint-pen-1-0mm-tip-0-32mm-line-black-pack-50-8373632-68632bc.html) |
| Bic Cristal, 0.7 mm ball | line about 0.3 mm | source, one retailer | [AOS](https://www.aosonline.co.uk/prdctrl-bic-cristal-ballpoint-pens-ultra-fine-0-7mm-black-pack-of-20-992603-222203e0) |
| Pilot G2, 0.7 mm gel | line 0.39 mm | source, retailers | [Bruneau](https://bruneau.it/en/product/pilot-g2-ballpoint-pen-0-39-mm-black-20-pieces/776446) |
| 0.5 mm rollerball | line about 0.3 mm | source, retailers | [Post CH](https://shop.post.ch/en/stationery/writing-utensils/rollerball-pens/pilot-roller-v-ball-0-5mm-bl-vb5-r-rot/p/801680) |
| Test machine ranges | angle 60 to 90 degrees, load 0.1 to 5 N, speed 1 to 10 m/min, line pitch 1 to 5 mm | source, read directly | [ISO 12756:2016](https://cdn.standards.iteh.ai/samples/69121/85105e8e979a4045a3b78c65ce22ec88/ISO-12756-2016.pdf) sample |
| Standard write test | 1.5 N, 4.5 m/min (75 mm/s), spiral | source, search summary only | [ISO 12757-1:2017](https://standards.iteh.ai/catalog/standards/iso/a65f0cd4-73e7-4465-86b0-aa8b2e2a0a0c/iso-12757-1-2017) |
| Ink film on the ball, written film | order of 10 um | source, a course project's estimate | [Reverdy 2010](https://www.princeton.edu/~stonelab/Teaching/PaulReverdy%20finalPaper.pdf) |
| Film break-up speed | about 100 mm/s in 2D, about 0.7 m/s for the real geometry | source, modelled estimate | same; the report finds these speeds sit outside normal writing |
| Ink feed | carried by the ball's rotation, so supply follows distance | source | [IIT 2023](https://www.iit.edu/news/wetting-ball-improving-ballpoint-performance) |
| Ink at rest | thixotropic, semisolid until sheared | source, one maker | Reverdy, quoting Fisher Space Pen |
| Skipping | "the ink is not lubricating the ball completely" | source | IIT 2023 |

## Line defects

| Fact | Value | Status | Source |
|---|---|---|---|
| Striations | "fine non-inked streaks", from defects or debris on the ball housing | source | [Lewis 2003](https://journal.asqde.org/articles/94) |
| How common | 22.7% of 132 new pens, 80.3% of 117 used pens | measured | same |
| Variation | consecutive strokes from one pen differ | measured | same |
| Memory effect | streaks from the last stroke print at the start of the next | source | Hung and Leung 1995, via Lewis |
| Streak on a curve | starts at the inside edge, ends at the outside edge | source | Hung and Leung, Snape, via [Devlin 2015](https://journal.asqde.org/articles/213) |
| Goop | excess ink from the ball exterior reaching the paper | source | [Yadav 2021](https://journal.asqde.org/articles/279) |
| Where goop lands | "after a curve or sharp change" in direction | source, search excerpt of a 1954 paper | full text blocked |
| Dry start | ink dried on the ball leaves a void or flaky deposit first | source | Devlin 2015 |
| Stroke ends | freely written strokes taper at start and end | measured on copies | Yadav 2021 |
| Ink on fibres | builds up on the upstream side, examiners called direction 97.6% correct | measured | Devlin 2015 |

## The hand

| Fact | Value | Status | Source |
|---|---|---|---|
| Tilt | mean 62.4 degrees, SD 7.5, 95% within 47 to 77 | measured, 20 people, 4,760 trials | [Xin 2012](https://www3.cs.stonybrook.edu/~xiaojun/pdf/pta.pdf) |
| Azimuth, right-handers | mean 131.6 degrees, SD 21.5 | measured | same |
| Force | 95% of samples between 1.6 and 4 N (sensor limit) on a tablet | measured, glass surface | same |
| Force against size | rises with the log of the size index, so bigger moves press harder; tilt barely moves | measured | same |
| Force at landing | starts from zero on that tablet | measured | same |
| Speed in signatures | mean 87.7 mm/s, people range 38 to 226 mm/s | measured, 20 adults | [Ghali 2013](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3642185/) |
| Top speed | order of 100 mm/s, up to about 500 mm/s | source, estimate | Reverdy 2010 |
| Speed in curves | slows as curvature rises, the two-thirds power law | measured | [Lacquaniti 1983](https://www.ece.uvic.ca/~bctill/papers/mocap/Lacquaniti_etal_1983.pdf), [Viviani 1991](https://ece.uvic.ca/~bctill/papers/mocap/Viviani_Schneider_1991.pdf) |
| Tremor | 8 to 12 Hz, grows when accuracy matters; a second peak at 2 to 4 Hz | source, search excerpts | [Lee and Cheng](https://yadda.icm.edu.pl/baztech/element/bwmeta1.element.baztech-9d735673-cb88-4480-a3cf-07261893bae6/c/Lee_Cheng.pdf) and pointing studies |

## The paper and the printer

| Fact | Value | Status | Source |
|---|---|---|---|
| Fibre width | hardwood kraft 17.7 um, softwood kraft 26 um | source, table | search summary of a fibre table |
| Fibre length | hardwood 0.76 mm, softwood 2.35 mm | source, table | same |
| Ink penetration, one ink | good at 12 um or less, poor above 20 um | source, patent test | [US 11697743](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11697743) |
| Printer 2 resolution | 600 dpi only, one pixel is 42 um | measured, asked the printer | `ipptool` |

## Rules the model enforces

1. **The caller never sets width.** It comes from the ball. A stroke asks for a force in newtons.
2. **Width stays nearly constant.** Light force gives a paler, grainier line of almost the same width. Measured in the reference.
3. **Bigger writing looks thinner only because the pen stays the same.** There is no formula for this. The old `nib` rule that changed width by size was wrong.
4. **Darkness builds from passes,** limited by paper coverage.
5. **Force is a function of time, and position follows speed.** A fast stroke tapers over a longer distance, a slow one ends blunt.
6. **The tip of a taper is short.** Contact width follows the cube root of force (Hertz contact), so it holds near full width and narrows only as the ball leaves the paper.
7. **Speed follows the two-thirds law inside a bell** from landing to lift-off.
8. **Tremor runs in time,** so its wavelength on paper is speed divided by frequency. Slow lines shake tighter.
9. **The smallest mark is the contact patch.** No hairlines, and no dots smaller than the track.
10. **Ink lands on fibres,** so the edge of a line is rough at fibre scale.
11. **Streaks, blobs and dry starts have causes:** housing debris, sharp turns and pauses.
12. **The result is a one-bit page at the printer's 600 dpi,** so the printer adds no halftone screen of its own.

## Assumed, and replaceable by one real test

| Value | Used for | How to settle it |
|---|---|---|
| Force-to-darkness curve (`F_c`, `gamma`) | how pale a light line gets | fitted to the photo's darkness spread, not to force. Write lines on a kitchen scale and scan them. |
| `F_sat` 0.6 N, `width_gain` 0.15 | width against force | same scan |
| Rise and fall times, 18 and 22 ms | taper length | film or tablet recording |
| Tremor 0.018 mm, wander 0.04 mm plus 0.003 per mm | line wobble | scan freehand lines at 1200 dpi |
| Stroke speed `45 * L^0.45` | speed against stroke length | anchored only at the signature mean |
| One blob per about 150 mm of line, streak chance 0.35 per stroke, dry start after about 30 s | defect rates | count them on a scanned page |
| Paper texture (oriented noise, not simulated fibres) | grain | compare with a 1200 dpi scan |
| Gel and rollerball settings | other pens | only line widths have a source |

A 1200 dpi scan of a page written with your real pen would replace most of this table.

## Pilot Hi-Tecpoint V5 (BX-V5): factors to model and calibrate

The user's pen, added 28 Nov 2026. 0.5 mm rollerball, nominal 0.3 mm line, three-dimple needlepoint, liquid-ink regulator (source: [Pilot EU catalogue 2024](https://www.pilotpen.eu/wp-content/uploads/2024/01/pilot_catalogue_eu_2024.pdf)). Start at 0.3 mm stroke width. Every other row is unmeasured until a calibration sheet is scanned. Liquid ink behaves differently from ballpoint paste, so the ballpoint rows above don't carry over.

**Published facts for BX-V5-B** (user's research, 28 Nov 2026; status: source, not checked by me):

| Fact | Value | Source |
|---|---|---|
| Type | capped, non-refillable liquid-ink rollerball, EAN 4902505085680 | [Pilot EU catalogue](https://www.pilotpen.eu/pilot_eu_catalogue/) |
| Ball | 0.50 mm tungsten carbide, held by a stainless needle tube with three dimples | [Lyreco SDS](https://cdn-s1.lyreco.com/staticswebshop/sds/SPSP/6039977.pdf), [Pilot profile 2006](https://www.lapitagora.com/cm-files/2021/03/03/st-v5-v7.pdf) |
| Line | 0.30 mm nominal | Pilot EU catalogue |
| Feed | reservoir, ABS regulator, two polyacetal feeds, polyester gasket | Pilot EU catalogue |
| Ink | water-based dye ink, viscosity 3 to 5 mPa·s at 20 °C, density 1.06 to 1.11, pH 8 to 11 | [Pilot SDS 2016](https://cdn-s1.lyreco.com/staticswebshop/sds/FRLU/717243.pdf) |
| Ink make-up (2004 family sheet, ranges) | 55 to 68 % water, 25 to 38 % organic solvent, 5 to 7 % dye, 1.5 to 4 % additives | Pilot 2004 sheet |
| Ink fill and rated distance | 2.1 g, 1,500 m | Pilot profile 2006, Lyreco SDS |
| Average ink per mm (derived) | 2.1 g / 1,500,000 mm, about 1.4 µg per mm of line | arithmetic from the two rows above |
| Ink transfer against speed, pressure, tilt, dwell | no published data | must be measured |

What this means for the model: an ink about 3 to 5 times as thick as water soaks into the paper instead of sitting on the fibres, so the V5 uses `liquid=True` (solid line body, smooth edge, no fibre speckle). Water-based dye ink feathers along fibres on uncoated paper, which is why spread varies by place.

| Factor | What to model | How to measure it |
|---|---|---|
| Speed against ink | slower stroke, more ink per mm, so a wider and darker line. Delivery may change with speed | slow, normal, fast strokes; read width and darkness |
| Speed profile | accelerate after touchdown, slow into tight bends. Width and darkness follow the speed | same strokes, look at bends |
| Pressure | coverage, width and continuity at light, normal and firm force | three passes, ideally on a kitchen scale |
| Angle and direction | coverage and left/right edge difference for upright and tilted strokes in several directions | a star of strokes at two tilts |
| Touchdown | the first fraction of a mm: faint, full width, or a small dark spot | close-up of stroke starts |
| Lift | short fade or taper, or a rounded end on an abrupt lift | close-up of stroke ends |
| Pauses and dots | dot size and darkness grow with contact time. A stationary pen spreads ink on its own ([Kim et al., PRL](https://fluids.snu.ac.kr/Publication/writing_w_supp.pdf)) | dots held for 0.1, 0.5, 1 and 2 s |
| Flow after a lift | first few mm after a long pause compared with the next stroke in a fast hatch series | one stroke after 30 s, then a quick hatch row |
| Hatch shape | lines in a group follow the same surface, with small differences in length, curve and spacing | drawn hatch blocks |
| Stroke-scale drift | smooth shifts along the path that move neighbouring points in the same direction (low-frequency, beyond tremor) | long freehand lines |
| Cross-section | dark core, then tone falling into the paper on each side | sample across a scanned stroke |
| Fibres and feathering | ink wicks a short way along some fibres. Same paper texture drives edge roughness and coverage ([Kim et al., PRL](https://fluids.snu.ac.kr/Publication/writing_w_supp.pdf)) | 1200 dpi crop of edges |
| Paper | real white level, grain scale and shade variation | scan a blank patch of the same sheet |
| Crossings and retracing | extra darkness and spread for repeated and crossed passes, wet and dry | single, double and crossed lines, crossed at once and after drying |
| Scale | keep strokes in mm. 0.3 mm is about 3.5 px at 300 ppi, 7 px at 600 ppi, before blur | arithmetic |
| Scanner blur | render above final resolution, apply measured edge blur, then resample ([FADGI 2023](https://files.floridados.gov/media/709538/fadgi-2023-technical-guidelines.pdf)) | scan a sharp edge |
| Scanner tone | match paper white, ink black and the greys between with the same settings. Colour scans keep ink and paper tint (FADGI 2023) | grey steps on the sheet |
| Scanner processing | sharpening halos, grey conversion, compression only if present in the reference. Scanner software can sharpen on its own ([Epson V600 guide](https://support.epson-europe.com/onlineguides/en/perfv600/html/scan1_9.htm)) | compare with sharpening on and off |

**Calibration sheet.** With the real V5 on the target paper, draw straight lines, arcs, dots, short hatches, crossings and repeated passes. Scan dry at 600 ppi in colour with sharpening and automatic contrast off. Fit the rows above from that one sheet.

## Left out

- Upstream ink on fibres, striation fine detail and ink depth are smaller than or close to one 42 um printer pixel. Upstream ink and depth are not modelled.
- Effect of tilt on the track. No source found, so the model assumes none.
- Pushing against pulling strokes. No source found.
- Ink running out over a page. No source found.
- Pad softness under the paper.

Sources that blocked me: MDPI Colloids and Interfaces 7(2) 29, the 1954 goop paper, the 43-adult smart pen study, GB/T 26714 and Hung and Leung 1995.
