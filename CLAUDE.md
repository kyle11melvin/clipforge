# clipforge — working notes for Claude

Kyle Melvin (mortgage lender, Rev Mortgage, Orange County CA) uses this repo to turn phone footage and
screenshots into social videos. He does not write code and usually works from his phone. Treat this file as
his standing brief. Read it before touching anything.

## Start here, every session

1. Run `git fetch origin` and check `git for-each-ref --sort=-committerdate refs/remotes | head`. **If any `claude/*`
   branch is newer than `main`, merge it into your branch before reading anything** (2026-11-16: main sat at Nov 6 for
   ten days while seven sessions wrote their notes to unmerged branches, and Kyle noticed the work getting worse). Then
   read this file and the newest notes in `docs/log/`. **At the end of a session ask Kyle one line, "Merge to
   main?", and on yes merge and push it yourself.** It happened twice: on 2026-12-18 twenty branches (Oct 8 to
   Dec 14) were still unmerged, and `src/edl.mjs`, `src/graphics/slides.mjs`, the render `--stills/--mode`
   flags and a month of rules existed only on branches (see `docs/log/2026-12-18-branch-consolidation.md`).
2. Run `npm install` and `npm run doctor`. If doctor reports a missing browser or speech model, run
   `npm run setup` (downloads about 700 MB once). Nothing renders or transcribes until this passes.
3. Footage: the Google Drive connector can now list his `Clipforge` folder (and subfolders, by `parentId`), but its download tool caps at
   10 MB. For a real clip, find it by name with `search_files`, then fetch
   `https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t` with curl (works when
   the file is link-shared; a 153 MB video came through on 2026-11-05). A new upload is usually owner-only and
   the download then bounces to a sign-in page; the session cannot change sharing itself (auto mode refuses
   `share_file`), so ask him to paste the file's "Anyone with the link" share URL, which takes him ten seconds.
   If that still 403s, ask for a chat attachment.
   HEIC photos: `pip install pillow-heif`, then PIL with `exif_transpose` (ffmpeg and ImageMagick choke on the depth map).
4. Deliver on a private artifact page with a Save MP4 button, a contact sheet of stills and a reel cover
   (1080x1920 PNG, see `still.mjs`), then list what is still missing. End the session by adding a `docs/log/` note and folding any new preference into the matching skill (see "The four jobs").

## The standard job: a talking-head post with graphics

1. `node bin/clipforge.mjs build <clips folder> --name <post>` → `videos/<post>/final.mp4` (trimmed,
   captioned) and `transcript.json` (word timings).
2. Write the graphics composition at `graphics/<post>/comp.html`, starting from `graphics/siri-post/`.
   Probe stills, then `node src/graphics/render.mjs graphics/<post>/comp.html videos/<post>/final-graphics.mp4`.
3. Write `videos/<post>/cues.json`: for each phrase that calls for a visual, the footage time from the
   transcript, the graphics slice, `cut` or `pip`, and the phrase itself under `says`.
4. `node bin/clipforge.mjs broll videos/<post>/cues.json --output videos/<post>/final-broll.mp4`.
5. Contact sheet, artifact page, short report. Compare with the HyperFrames `talking-head-recut` route when
   time allows and note in the log which came out better.

## What exists

- `bin/clipforge.mjs build` — talking-head clips in, trimmed + captioned vertical video out (see README).
  iPhone footage is HDR (HLG); the cut step tone-maps it to SDR and writes a keyframe every second, which
  HyperFrames needs. Check `transcript.json` for misheard numbers ("2%" for "20%") before the render.
- `bin/clipforge.mjs reframe` (2026-11-05) — punch in and crop the empty space above his head for a story
  or any clip with no captions: `--zoom 1.3` with the window dropped as low as the zoom allows, `--probe`
  for numbered stills with the crop box. Show him the framings side by side at one time (as shot, 1.2, 1.3,
  1.4) and recommend one; on his indoor wall shots the head starts ~38% down and 1.3 is the right call.
  **Stories: no captions**, just the reframe, audio untouched. **Colour: `--keep-hdr`.** Every SDR
  tone-map of his HLG footage warms his skin (Kyle, 2026-11-05: "you made me orange again. Don't touch the
  coloring or warmth"), so anything with no graphics ships as 10-bit HEVC HLG exactly as shot. Stills for
  the page still need the hable conversion; say on the page that they run warmer than the file.
- `bin/clipforge.mjs broll` — cuts graphics into footage as `cut` or `pip`. `pip` accepts `width`, `x`, `y`,
  `border`, `borderColor`. A cue may name its own `graphics` file and `pip` box, so a full-frame slide and a
  small alpha overlay can share one cues.json (see `videos/iq-quiz/cues.json` in the 2026-10-23 log). Render the graphics as a landscape 1080x640 card (`--size 1080x640`) and pip it at
  the top (`y: 48`) so it sits in the sky above his head and never touches the captions.
- `src/graphics/render.mjs` — motion graphics: an HTML composition with `window.seek(t)` rendered frame by
  frame through headless Chromium, encoded by FFmpeg. `--probe t1,t2,...` makes a contact sheet of stills.
  `--workers 3` renders on three browser pages at once (about 2.5x faster in a 4-core session).
  `--alpha` renders a transparent background to ProRes 4444 (`.mov`) so text can float over footage with no
  panel; `comp.html#nocard` is the variant switch `graphics/20-down-myth` uses for that.
  If Playwright's own browser is missing it falls back to `CLIPFORGE_CHROMIUM` or `/opt/pw-browsers/chromium`,
  so `npm run doctor` complaining about Chrome does not block graphics renders.
- `src/graphics/still.mjs` — one full-size still of a composition (`--t`, `--size`), for reel covers.
  `graphics/20-down-myth/cover.html` is the cover template: a frame from the footage (`cover-frame.png`,
  grabbed with ffmpeg at a smiling, mouth-closed moment) with the headline above his head in Nunito
  ExtraBold, white with a 7 px black stroke, the look of his "POV: you're waiting for rates to drop" cover.
  Keep the headline inside the centre 1:1 (y 420–1500), not just the 4:5 (Kyle, 2026-10-28: "so it will fit
  in the little Instagram square"); draw that box on the check copy with `drawbox`. Check the last second of
  each take first: the smile as he reaches to stop recording is usually the best cover frame. He asks for a cover per reel and
  has his own opinion about the frame: show him a numbered strip of candidate frames (ffmpeg `tile` with
  `drawtext` of the index) and he answers with a number, or he sends his own selfie for it (2026-10-23; crop
  a phone screenshot's black bars first). Frames come from `cut.mp4`, which has no captions. The headline
  is his spoken hook, sentence case, and it should fill the space above his head: three lines at ~130 px
  from y=190 when his head starts around y=800 (Kyle, 2026-10-23: "move the text above my head since
  there's a lot of empty space above me").
- **Instagram Reels safe zone, every reel (Kyle, 2026-10-29, "Cuts off on the IG preview"):** on 1080x1920
  keep all type and anything that must be read below y=250 (back button, "Preview"), above y=1450 (username,
  audio, caption) and left of x=940 (like/comment/share column). Probe stills with those zones drawn in red
  before rendering. A three-line hook does not fit between the chrome and his head in a full-bleed selfie,
  so put the photo lower on a navy ground with a scrim blending the join (see `graphics/price-cuts/`).
- **Runway (2026-11-29)** — his Runway connector is attached (`mcp__Runway__*`, load with ToolSearch; `whoami` shows the
  credit balance). It generates stills and short clips on his plan's monthly credits. **At the planning step of every
  video, check where a generated shot beats a stock photo or a stand-in** (a house, a building, a street, an object
  nobody filmed; animating drawn stills for the personal account) and use it there. His face, voice, type and numbers
  stay real footage and clipforge graphics. Results are signed URLs to curl; a clip goes inside a rendered card the
  way `graphics/va-limit/overlay.html` does it (frames swapped in an async `seek()`). Say what it cost in credits.
- `.agents/skills/` — the 20 HyperFrames skills (symlinked into `.claude/skills/`), installed with
  `npx skills add heygen-com/hyperframes`. The ones that matter here: `talking-head-recut` (timed graphic
  cards over a clip that plays untouched, synced to the transcript, which is exactly the b-roll job),
  `embedded-captions` (35 caption identities, captions composited behind the subject), `motion-graphics`
  (HyperFrames' own version of a short graphic piece), `hyperframes-animation` / `hyperframes-keyframes`
  (GSAP timeline recipes). They route through `/hyperframes`. Use them for structure and caption styles,
  but Kyle's look and tone in this file win over any skill's defaults. HyperFrames skills want to update
  themselves on first use; ask before letting them.

## The four jobs (skills, 2026-11-21)

The rules for each kind of work live in a skill under `.claude/skills/`, not in this file. **Load the matching skill
with the Skill tool before doing that work**; each has a `SKILL.md` (the current rules and steps) and a `history.md`
(every past post of that kind, what Kyle said, which files to start from).

| When | Skill |
|---|---|
| A new post with no premise yet, ideas, a script, a skit, a caption, a Threads post | `clipforge-premise` |
| His footage of himself talking, for the lender account | `clipforge-talking-head` |
| Personal account: Broncos, family stories, screenshot jokes | `clipforge-meme` |
| A graphics-only post, carousel or Project brief (Coastal Money) | `clipforge-graphics` |
| Before he sees any stills or cut, and after every change | `clipforge-review` |

The order for a new post: premise → build (talking head, meme or graphics) → review → deliver → log.

**Keeping them current.** When Kyle states a standing preference, change the rule in that skill's `SKILL.md` (replace
the old rule, do not stack a "superseded" note on top), add the post and his verdict to its `history.md`, and add
anything he caught to the checklist in `clipforge-review`. This file only holds what applies to every job.

Parlay Derby (the pool's weekly recap) is a different repo; its notes are in `docs/parlay-derby.md`.

The REV Pipeline prototype (a clickable team CRM demo for his company, 2026-11-30) is not a video job. It lives in
`rev-pipeline/`; read `rev-pipeline/DESIGN.md` and `docs/log/2026-11-30-rev-pipeline-prototype.md` before touching it.
Made-up data only, and the `impeccable` skill is the review tool for it.

## How to work with him

- He reviews on his phone. Deliver video through a private artifact page with a Save MP4 button
  (`downloads` capability, saves to Photos via the share sheet) and a copyable caption. Attaching the file
  with SendUserFile as well does no harm. Footage comes in through Drive as "Start here" step 3 says; a chat
  attachment is the fallback.
- Rendered MP4s do not survive between sessions (gitignored, fresh container). When he asks for an old video,
  re-render it from its `graphics/<post>/` composition and send it; never tell him it is gone.
- Dictation can read "cut it" when he means "keep it" (2026-11-06). When a note would delete footage or words
  and the intent is unclear, keep it and ask one short question.
- Show a contact sheet of 4–5 frames before the full render and after every change. He catches layout
  problems fast from stills.
- His messages are dictated and often garbled. Read for intent ("Whew see we at on this" = "Where are we at
  on this?"). Confirm the intended wording when it will appear on screen.
- Ship the whole edit, then list what is still missing. He prefers seeing a finished cut and reacting.
- Captions: always draft one on the page (2026-10-28: "Don't you come up with the caption as well?"). It is
  not the spoken script; it adds what the video leaves out. When he writes his own and sends it, put that on
  the page as is. His caption voice: first
  person, plain talk, one idea per paragraph, the real math in dollars, no emoji, no hashtags. He has a
  free two-minute home-buying quiz he links from the comments ("Link is in the comments if you want it"),
  so the caption's ask can point there instead of a DM keyword.
- Keep replies short. When he has to do a setup step himself, one tap per line and nothing else (long replies
  made him angry, 2026-10-14). He said "You're getting a little smarter" when the work matched the point of the post,
  and "you nailed that" when the shooting plan was concrete: five short lines, one take each, a reaction shot.
## Project log

`docs/log/` holds one note per working session: what was built, what Kyle asked for, what he reacted to.
Read the latest one at the start of a session. Add a new one at the end of any session that produced a
video or changed the pipeline, and fold any new standing preference into the matching skill.

## The Instagram brand: Coastal Money (2026-10-11)

Kyle's Instagram posts use his personal design system, **Coastal Money** (dictated as "Costa money" or
"coastal money guy"). The full guide is `graphics/brand/coastal-money/GUIDELINES.md`, with his portraits
beside it and the fonts in `graphics/fonts/` (Sora, Manrope, Caveat; load them with `@font-face`, never
substitute). Read the guide before any Instagram post. For Instagram, Coastal Money wins over the Rev
Mortgage flyer look above; the motion rules (word-by-word rises, back-eased pops, a beat before the turn)
stay. The short version:

- Personal brand, never Rev Mortgage. No logo, no icons, no emoji, no cards, shadows, stamps or gradients.
- Pacific navy `#173F4F` and warm sand `#EFE9DE` grounds; terracotta `#D77B52` only for the thing read
  first; sea glass `#A9C0B9` (on navy) / `#7E9A93` (on sand) for labels only; ink `#0E2A35` text on sand.
- Sora Bold headlines (sentence case, never all-caps), Manrope body and tracked uppercase eyebrows, one
  Caveat line per slide. Oversized numerals (`01`, `02`, `$203,090`, `DM`) are the signature device.
- Hook: two-tone headline, sand line then the terracotta turn, a muted continuation line at the bottom.
- **No call to action, no name and no portrait on any slide, carousel or clip** (Kyle, 2026-10-20, restated 2026-12-18). The ask (a DM keyword, the quiz link) goes in the caption, which he writes. A carousel ends on its last content slide; a reel ends on his last word. Caption keywords in use: CONV, VA, DSCR, WAIT, BUYDOWN, POINTS, PMI; QUIZ as a comment keyword.
  `graphics/wait-or-buy-cm/` is still the reference look, but drop its closing CTA slide (DM ask, portrait, name,
  NMLS, disclosure) when copying it.
- **Never put his NMLS number, cell, email or any disclosure or disclaimer on a slide or in a video unless
  he asks for it in that request** (Kyle, 2026-10-12, restated 2026-12-18: his Instagram profile carries his
  NMLS number, which covers compliance). This replaces the old "keep the disclosure line" rule and the guide's
  sign-off block.
- **No AI-generated photos on a hook slide** (2026-10-12). The hook is the navy type hook. (AI frames are fine
  for personal-account story pieces; see `clipforge-meme`.)
- **Kyle's call (2026-10-11): ignore the guide's compliance section.** Rates and payments may appear on
  screen; he decides what he posts.
- **Carousels are stills, not video** (2026-10-13): 1080x1350 PNGs, each with its own Save button.
  `src/graphics/slides.mjs` renders one `section.slide` per slide (`graphics/bank-statements/`), or one
  composition renders reel, carousel and story with `render.mjs --mode carousel --size 1080x1350 --probe ...
  --stills <dir>` (`graphics/buydown-cm/`).
- This repo is public: do not write anything private from his email into it.

## The Coastal Money Claude Project

Kyle also has (or is creating) a claude.ai Project named "Coastal Money" for planning posts from his
phone. Its instructions are `docs/claude-project-instructions.md`; keep that file in step with this one
when a brand or tone rule changes. The Project writes scripts, captions and carousel handoffs; it cannot
render. A brief that arrives here starting "send this to clipforge" came from it: build the video from the
brief, in `graphics/wait-or-buy-cm/` style, and deliver as usual.
