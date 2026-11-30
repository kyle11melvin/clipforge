# 2026-11-29 — Harbor holidays (personal account)

**Ask:** "Check out the new video in Google Drive. Titled holiday. This is separate from my lender account so be
creative. Use runway to make this a cool shot."

**Footage:** `Holidays` in his Drive root (not the Clipforge folder), 21 s, 4K60 HLG vertical: a walk past the lit
`#HAPPYHARBORDAYS` letters at dusk (0–12.9 s close), his own whip pan (13.3–14.1 s), then a wider pass. The file was
private; he turned link sharing on when asked, then the usual curl worked.

**Built:** `graphics/holiday-harbor/` (`overlay.html`, `assemble.sh`). 11.4 s: the close pass at 3.58x under
"Christmas in Orange County / what it looks like", the real whip, and inside the whip blur a dissolve to a Runway
edit of the wide pass as a snowy night with string lights ("what it feels like"). Sound is the clip's own ambience
plus one soft air hit; no music.

**Runway, what was learned (238 credits, 558 → 320):**
- Aleph 2.0 with a keyframe (216 credits for 7.1 s) looked great on the keyframe but **rewrote the sign** to
  "#HAPPYBORDAYS" and drifted to sand-coloured snow away from the keyframe. The keyframe only showed four letters,
  and everything out of that frame was invented. Not usable.
- `flux-video-edit` (22 credits for the same 7.1 s) kept every letter and gave white snow. It returns 704x1248 at
  24 fps, so it is scaled up with lanczos + a light unsharp; fine on a phone for a night shot.
- For footage with **real lettering**, try `flux-video-edit` first and read every letter on a contact sheet before
  building. Aleph is for shots where nothing has to be read.

**Delivered:** private page with Save MP4, caption, cover (a frame of the snow shot with the headline) and stills.
No verdict from Kyle yet. Instagram may want its AI label on this one.

**Round 2.** Kyle: "That's good get rid of the first scene with what it actually looks like and just keep the last
scene. Also get rid of the text." Now 6.5 s: only the snow shot from 0.5 s in, no type, the clip's own ambience.
`overlay.html` is no longer used. My looks-like/feels-like framing and headline were more than he wanted: when he
says "make this a cool shot", deliver the shot.
