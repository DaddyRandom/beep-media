# BEEP – "What Gets You Outside?" campaign

Status: **for Abrams's approval only.** Nothing is uploaded to TeePublic, posted or listed.

Idea: every hunt is a small outdoor adventure, so BEEP widens its audience to adventure and outdoors.

## Contents
- `print/` – 12 print PNGs (6 designs x dark + light), 6500x5525 transparent. Dark = white ink (black tee), light = black ink (white tee).
- `mockups/` – flat tee mockups (black tee for dark, white tee for light). `contact_sheet.png` shows all 12.
- `mug/` – "Coffee, then coil." 11 oz mug art (2700x1200 transparent + on white) and a mug mockup.
- `video_prompts/what_gets_you_outside_video_prompts.md` – Veo/Flow prompts (9:16, ~8 s shots) for 7 video concepts, with edit-time text placement, captions and hashtags.
- `src/` – build scripts (`build.py`, `mug.py`). `work/detector_icon_*.png` – the generated single-ink detector icon.

## House style
Anton 900, all caps, consistent letter height, official 526 px BEEP badge flush bottom right 400 px under the text, clean single ink.
Per Abrams's hoodie sizing rule (one shared TeePublic scale, hoodie print about 10"x10" max, top-aligned, must clear the front pouch pocket), every art bounding box is kept to 72% of the canvas width (4680 px) or less. Two designs step the Anton size down (still one size per design) to meet that.

| Design | Anton size | Art bbox (px, x0,y0,x1,y1) | W x H |
|---|---|---|---|
| w1 What gets you outside? (+ detector icon) | 820 | 920,773,5591,3643 | 4671 x 2870 |
| w2 Out here for the adventure. The finds are a bonus. | 780 | 962,773,5545,4663 | 4583 x 3890 |
| w3 Sun's up. Coil's down. | 900 | 1059,773,5469,3369 | 4410 x 2596 |
| w4 Less screen time, more scan time. | 900 | 1169,773,5366,4342 | 4197 x 3569 |
| w5 Every beep is an adventure. | 900 | 1308,773,5205,4224 | 3897 x 3451 |
| w6 Coffee, then coil. | 900 | 1525,773,4984,3367 | 3459 x 2594 |

Dark and light versions of each design share the same bbox.

Mug: 2700x1200 canvas, art 1100x825 centered (bbox 800,187,1900,1012). Center H+V on TeePublic, no Top Align, white background color.
