---
name: real-pen
description: Physical pen model for anything that should look written or drawn by a real pen on paper. Load before making handwriting, handwritten notes or letters, ink sketches, pen portraits, hatching or any page meant to pass as real pen work, and before tuning stroke width, pressure, texture or line quality in those jobs.
---

# Real pen

A real pen has limits that decide how its marks look. Send strokes through `realpen.py`. The pen sets line width, so the job only asks for a force.

Files in this folder:
- `realpen.py`: the library and a JSON command line.
- `SPEC.md`: every fact and number, its source, and whether it is measured, sourced, fitted or assumed. Read it before changing a constant.
- `notes_render.py`: renders stroke JSON from the handwriting engine.
- `measure_reference.py`: measures line width and darkness in a photo of real pen work.

## Use

```python
import sys; sys.path.insert(0, '/home/hex/.claude/skills/real-pen')
from realpen import Sheet
s = Sheet(210, 297, pen='ballpoint_fine', seed=7)   # ballpoint_medium, ballpoint_fine, gel_07, gel_05, rollerball_05
s.stroke(points_mm, force=0.8, pause_s=0.3)         # force in newtons
s.finish(); s.save_pdf('page.pdf'); print(s.report())
```

Other languages write JSON and run `python3 realpen.py plan.json out.pdf`. The handwriting engine writes a stroke file per page with `REALPEN_DUMP=1`.

## Planning marks for a real pen

1. Choose the pen first. If there is a reference photo, measure it with `line_stats` and match it. The measurement reads a true 0.35 mm line as about 0.42 to 0.46 mm, so run both images through the same simulated camera before comparing.
2. Ask for force, never width. Typical values: 0.25 to 0.45 N for a faint construction line, 0.5 to 0.9 N for hatching and writing, 1 to 2 N for a firm line.
3. Light marks stay wide and turn grainy. To get a lighter tone, use less force or more space between lines.
4. Dark areas come from stacked passes with white left between them. Do not use thick strokes.
5. Space hatching at 1.5 times the line width or more unless the area is meant to fill in.
6. Do not plan a detail smaller than the line. Teeth, lashes and small letters must be readable at the pen's real width.
7. Restated lines need offsets larger than the line width, or they merge into one fat line.
8. Bigger writing looks thinner because the pen stays the same. Do not add a size-to-width rule.

## Checks before showing the work

- Read `report()`: hand minutes should be plausible for the page, and blobs and dry starts should be occasional.
- Compare width and darkness percentiles against a reference when one exists, and state the remaining gap with numbers.
- Look at the whole page and at a zoomed crop. Measurements cannot judge a drawing.
- Keep ink at least 8 mm from the page edge. Printer 2 clipped ink closer than that.
- Output is a one-bit page at 600 dpi, the resolution printer 2 reports. Print with `print-scaling=none`, and print only when asked in that message.

## Honest limits

The force-to-darkness curve, taper timing, tremor size and defect rates are fitted or assumed. `SPEC.md` lists them. A 1200 dpi scan of real writing would replace most of them. Tell the user which values are still assumptions when it matters to them.
