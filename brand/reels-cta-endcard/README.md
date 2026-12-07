# BEEP Reels CTA end card — Shirt's linked in bio

Approved by Abrams on December 6, 2026. He then asked for a store QR on the ending logo from here out, so **v2 is the card to use on new Reels.** v1 (no QR) is kept here and was not replaced.

Reusable 3.0-second 1080×1920 bumper. One clear next step, on screen and out loud: **Shirt's linked in bio.**

Store link is always `beepdetecting.dashery.com` (QR opens `https://beepdetecting.dashery.com`). Never TeePublic.

## v2 (use this)

Navy modules on cream, error correction H, quiet zone, no logo in the center. 360 px on the full-screen card, 300 px on the overlay, with a bold **SCAN TO SHOP** label. Decoded back to the store URL from the rendered still and from a sample hold frame (zbarimg and OpenCV).

- `endcard_cta_3s_v2.mp4` — full-screen card with house beep sting and a free TTS stand-in.
- `endcard_cta_3s_silent_v2.mp4` — same picture, silent bed for Abrams to record over.
- `endcard_cta_1080x1920_v2.png` / `endcard_preview_v2.jpg` / `contact_preview_v2.jpg`
- `qr_beepdetecting_dashery.png` — standalone QR master.
- `overlay/endcard_cta_overlay_3s_v2.mov` — ProRes 4444 with alpha.
- `overlay/endcard_cta_overlay_v2.png` and `endcard_cta_overlay_frames_v2.zip` (90 PNG frames).
- `sample/short_01_dig_sift_washington_quarter_cta_v2.mp4` — Nov 2 short with the v2 card (original left untouched).


## 4:5 feed post

On December 7, 2026, Abrams asked for the v2 card as a regular Instagram and Facebook feed image, not a profile banner.

- `endcard_feed_post_1080x1350.jpg` / `endcard_feed_post_1080x1350.png` — 1080×1350 still of the v2 card with a 360 px store QR. Decodes to `https://beepdetecting.dashery.com` (zbarimg and OpenCV).

## v1 (kept)

Same bumper without the QR: `endcard_cta_3s.mp4`, `endcard_cta_3s_silent.mp4`, `endcard_cta_1080x1920.png`, `overlay/endcard_cta_overlay_3s.mov`, and the v1 sample / overlay frames zip.

## Shared

- `audio/shirts_linked_in_bio_tts.wav` (and `.mp3`) — stand-in VO only. The best take is Abrams saying the line himself outdoors.
- `cta_notes.md` — how to edit, safe zones, and paste-ready captions for Instagram, Facebook, and YouTube Shorts.

## How to use

Cut any old logo-only end card, then crossfade about 0.4 seconds into `endcard_cta_3s_v2.mp4` (or the silent v2 file with Abrams's VO) and hold. Overlay is optional for a linger; time it so the find is not under the lower panel.

The shirt in the card is the live BEEP Yeah white-ink design on a black classic tee (listing 103152007). This is a brand example, not a single-SKU ad.

Work intermediates, the local QR venv, and loose unzipped frame folders are not in this repo.
