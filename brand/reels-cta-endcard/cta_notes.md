# BEEP Reels CTA — Shirt's linked in bio

## Use v2 from here out

Abrams approved the end card on December 6, 2026, then asked for a QR code to the store on the ending logo going forward. **v2 is the card to use on new Reels.** v1 (no QR) is kept in this folder for reference and is not deleted.

v2 adds a scannable QR for `https://beepdetecting.dashery.com` (navy modules on cream, error correction H, quiet zone, no logo in the center). On the full-screen card the code is 360 px; on the overlay it is 300 px. Bold Anton label: **SCAN TO SHOP**. The QR was verified to decode to that URL from the rendered still and from a hold frame of the sample short (zbarimg and OpenCV).

| v2 file | What it is |
|---|---|
| `endcard_cta_3s_v2.mp4` | Full-screen card with QR, house beep, TTS stand-in |
| `endcard_cta_3s_silent_v2.mp4` | Same picture, silent bed for Abrams's VO |
| `endcard_cta_1080x1920_v2.png` / `endcard_preview_v2.jpg` | Settled still and chat preview |
| `qr_beepdetecting_dashery.png` | Standalone QR (656 px master) |
| `overlay/endcard_cta_overlay_3s_v2.mov` | ProRes 4444 with alpha, CTA + QR |
| `overlay/endcard_cta_overlay_v2.png` | Static transparent overlay |
| `overlay/endcard_cta_overlay_frames_v2.zip` | 90-frame PNG sequence with alpha |
| `sample/short_01_dig_sift_washington_quarter_cta_v2.mp4` | Sample short with the v2 card |
| `contact_preview_v2.jpg` | Contact sheet |

How to edit is the same as v1: cut any old logo-only bumper, crossfade about 0.4 s into the 3.0 s card, and hold. Prefer the silent v2 file if Abrams records "Shirt's linked in bio" himself.


## 4:5 feed post

Abrams approved the v2 card, then asked for it as a regular Instagram and Facebook feed image, not a profile banner.

`endcard_feed_post_1080x1350.jpg` and `endcard_feed_post_1080x1350.png` are a 1080×1350 (4:5) still built from the v2 assets: navy field, gold boxed BEEP logo, live BEEP Yeah tee, 360 px store QR, bold **SCAN TO SHOP** and **SHIRT'S LINKED IN BIO**, and `beepdetecting.dashery.com`. The QR decodes to `https://beepdetecting.dashery.com` from the PNG, the JPEG, and a crop (zbarimg and OpenCV).

Posted via Buffer as a share-now image post on December 7, 2026, to Instagram @beepdetecting and the BEEP Facebook Page.


---

Reusable 3.0-second end card for every Reel, Short, and Facebook Reel. One clear next step, on screen and out loud.

Abrams approved the v2 end card on December 6, 2026. On December 7 he asked for it as a regular feed image post (not a profile banner). That 4:5 still is `endcard_feed_post_1080x1350.jpg` (and the matching PNG). v1 and v2 9:16 files were not overwritten.

## The line

**Shirt's linked in bio.**

Say it out loud. Show it on screen. Same words every time.

The best version is Abrams saying it himself at the end of the hunt — he's already outside in every video. The TTS file is only a stand-in so the timing can be checked. Once he records the line (phone is fine, same outdoor sound as the clip), drop that take on the silent end card.

## What's in this folder

| File | What it is |
|---|---|
| `endcard_cta_3s.mp4` | Full-screen 1080×1920 card, 3.0s, 30 fps. House beep sting + TTS stand-in. Use this to preview. |
| `endcard_cta_3s_silent.mp4` | Same picture, silent audio bed. Replace the track with Abrams's VO. |
| `endcard_cta_1080x1920.png` | Settled still of the card. |
| `endcard_preview.jpg` / `contact_preview.jpg` | Chat previews. |
| `audio/shirts_linked_in_bio_tts.wav` (also `.mp3`) | Stand-in VO only, 1.87s. Free Edge TTS, voice `en-US-BrianNeural`. |
| `overlay/endcard_cta_overlay_3s.mov` | ProRes 4444 with alpha, 3.0s. For a linger shot instead of a full cut. |
| `overlay/endcard_cta_overlay.png` | Static transparent PNG (logo + CTA panel). |
| `overlay/endcard_cta_overlay_textonly.png` | Smaller text-only panel, less coverage. |
| `overlay/frames/ov_0000.png`–`ov_0089.png` | 30 fps PNG sequence with alpha, if an editor prefers a still sequence. |
| `sample/short_01_dig_sift_washington_quarter_cta.mp4` | The Nov 2 "What's under the white sand?" short with this CTA applied. Original file was not overwritten. |

## How to put it on a Reel

Default method (recommended):

1. Cut off any old logo-only end card so you don't get two bumpers in a row.
2. After the find (or the last beat of the clip), crossfade about 0.4 seconds into `endcard_cta_3s.mp4` — or into the silent version if you're laying Abrams's VO.
3. Hold the card for the full 3.0 seconds. Don't fade it out; let the platform end the video on the hold.
4. If he records the line on the beach as part of the clip, leave a breath after he says it, then go to the silent card. If he records it later, start his VO about 0.3–0.4 seconds into the card so the words land once the type is on screen.

Overlay method (optional, for a linger on the find):

- Drop `endcard_cta_overlay_3s.mov` (or the PNG sequence) over the last 3 seconds.
- The panel sits in the lower content band, above the caption/timeline safe area. Time it so the coil, the hands, or the find are not under that panel. If the subject is still in the lower third, use the full-screen card instead.
- Use the ProRes `.mov` or the PNG frames. Do not use a flattened file with no alpha.

## Safe zones and contrast

All type and the shirt sit inside conservative IG / TikTok / YouTube Shorts safe zones on a 1080×1920 frame:

- Top 250 px, bottom 400 px, left 80 px, right 150 px (right-rail icons).

Cream type on navy, gold on "IN BIO," Anton for the CTA, Oswald Bold for `beepdetecting.dashery.com`. The black shirt has a soft shadow and a light gold glow so it doesn't melt into the navy.

On the sample, the CTA type only comes up after the navy card has replaced the find. The 0.4s crossfade briefly mixes the logo and shirt over the last frame of the hunt; the words themselves do not cover the subject.

## The shirt in the card

The product shot is the live **BEEP Yeah** white-ink design on a black classic tee (Funny Detecting Quips, Dashery / TeePublic listing 103152007, live Dec 5, 2026). It is a current store shirt, not a campaign leftover.

Not used: Why Dig Everything, Not My Emergency, Wheat Pennies Count, Clad King, or Harvest Sign.

This card is meant to be reused on every Reel, so the shirt is a brand example, not a single-listing ad. The CTA points to the store in bio, not one SKU.

## Store link

Always **beepdetecting.dashery.com**. Never say TeePublic in on-screen type, VO, or captions.

Instagram, TikTok, and YouTube Shorts should have that URL in the profile / channel bio. Facebook should have it on the Page. The end card also writes the URL on screen so a viewer who misses the bio still sees where to go.

No age numbers in this CTA or the captions below.

## Caption CTA (paste-ready)

Keep the same spoken/on-screen line in the caption, and write the store URL so it is tappable or copyable. Add the usual BEEP hashtags if you want; don't pile on new ones.

**Instagram Reel**

```
Shirt's linked in bio.
beepdetecting.dashery.com
```

**Facebook Reel**

Facebook doesn't use "bio" the way Instagram does, so the caption spells out the shop link. The end card (and the spoken line) stay the same for consistency.

```
Shirt's linked in bio.
Shop: beepdetecting.dashery.com
```

**YouTube Short**

Put the same two lines in the description (the on-screen title can stay the hunt hook). Also keep the store URL in the channel description.

```
Shirt's linked in bio.
Shop BEEP merch: beepdetecting.dashery.com
```

## Sample details

- Source (untouched): `/workspace/BEEP_designs/videos/beach_vlog_2026-11-02/shorts/short_01_dig_sift_washington_quarter.mp4` (17.4s, already ended on the old logo card for only ~1s).
- Sample output: `sample/short_01_dig_sift_washington_quarter_cta.mp4`
- Hunt cut at 16.50s, 0.40s crossfade, 3.00s card, total 19.10s.
- Mix: original audio fades across the crossfade; house beep at the cut; TTS stand-in on the card.

## Style notes

The card follows the house navy end-card look (gold boxed BEEP logo, cream URL, navy field) already used on beach and hunt Shorts, with the new CTA and a live shirt added so the bumper actually asks for a click.
