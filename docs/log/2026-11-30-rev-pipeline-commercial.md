# 2026-11-30 — REV pipeline concept commercial

Not an Instagram post. Kyle is exploring a team CRM for his company (Bird Dog's function, a new face) and asked for
"a commercial": the best-case deal from lead to funded, with pop sounds, in the REV palette and the glass look he
approved the same day ("not bad... I like the glass look", then "do more of the Rev Mortgage brand").

- `graphics/rev-crm-commercial/comp.html` — 1920x1080, 46.5 s, eight scenes: open, lead in, the day's calls, the
  pipeline, processor handoff and tasks, underwriter conditions in plain words, funded, close. REV wordmark from his
  REV Mortgage Design System; Outfit / Chakra Petch / Poppins as local woff2 in `fonts/`. Electric Blue for action
  with black type on it, Builder Yellow only for money, glow and glass on deep grey (the brand guide says flat colour
  only; the glass is his call).
- Generic `data-rise`, `data-pop` and `data-words` attributes drive entrances; every `data-pop` is also a "pop" sound
  cue. `window.CUES` in the comp is the one list of sounds; `assemble.mjs` reads it through Chromium and mixes the
  bundled HyperFrames SFX (Pixabay licence) over `src/music/warm.py` (`--dur 46.5 --swell 38.75`).
- Render: `--size 1920x1080 --duration 46.5 --workers 3`. Final mix lowered 2 dB after the first pass peaked at 0 dB:
  mean -17.6 dB, max -1.8 dB.

What led here, for the next session: four flat mockups in a row were rejected ("garbage") before he said what he
wanted was the polish of the clipforge videos on a CRM. Numbered look options did not land either. What landed was
motion, glass, oversized numerals, then REV colours on top. All sample data; nothing from his real book.

## Cut 2, same day

Kyle on cut 1: "pretty good... a little slow", then "way too slow", "do more toward the design system of Rev
Mortgage", "get some musical background on it", and the story he wanted: an agent calls, the phone rings, you answer,
intake, pre-approval, home shopping, in contract (show a contract), the processor grabs it, into underwriting.

- 33.5 s, one beat every two to three seconds. After the call and intake, one stage track runs across the top and a
  Dana pill hops node to node (whoosh on the move, pop on arrival) while the headline and detail swap underneath.
- New beats: a purchase agreement that gets signed with an "Offer accepted" chip; the file flying from his REV headshot
  to the processor ("Picked up"); processor to underwriter with three numbered steps.
- REV design system, read from the artifact's components this time: Eyebrow is a solid blue tag with black type,
  AccentRule (140x8) under each headline, AccentChip is solid, StepItem is a blue number circle, panels squarer,
  Title Case headlines at Outfit 700 / -2%, body Poppins 700, primary logo on open and close, secondary in the corner.
  The yellow background glow is gone so blue is the only accent until an achievement (approved amount, funded).
- Music: Runway, instrumental, 12 credits (42 s came back for a 34 s ask; the first 33.5 s is used with a fade).
  Bed gain 0.5 under the effects. Final mean -15.5 dB, max -2.0 dB. Not heard by Claude.
- `make-sfx.sh` rebuilds the synthesised phone ring and trimmed typing sound (`*.mp3` is ignored).

## Cut 3, same day

Kyle on cut 2: "That's good." He wanted more clarity on the conditional approval: how garbage it is as the underwriter
sends it, then the clean terms the loan officer and processor both read "without them having to do anything... that's
the best part." The conditions beat is now two beats (22.2 to 29.2 s), and the film is 37.3 s.

- "The Underwriter Sends This." A pale sheet of seven made-up conditions in underwriter shorthand creeps upward under
  a red "As the underwriter wrote it" chip, then a blue scan line runs down it.
- "You Both Get This." Four plain rows sorted by who owes them, "and three more, written the same way", then three
  chips: loan officer sees it, processor sees it, borrower gets the list. Sub line: "Nobody retyped a thing."

## Cut 4, same day

Kyle's storyboard, dictated: the agent's phone goes "ring ring ring", answer, intake, pre-approved with a ding, home
shopping with real pictures of people shopping, putting in an offer and being excited, then "the clock starts" when
they are in contract, "get your keys on time", and a fun celebration at the end. Film is 42 s, the length of the track.

- Three rings before the answer; a ping when the approved amount lands.
- Home shopping is three Runway stills as tilted prints (touring, the house, the cheer) with an "Offer In!" chip.
  Southern California homes, no signs or numbers. 4 credits each at 1K, 6 for the 2K keys frame (18 total, 290 left).
- A closing clock pill pops in bottom left at "In Contract" (three soft ticks), counts 21 days down across the
  processing beats and turns yellow "On Time · Closed in 21 days" at Funded.
- New full-bleed scene before the end card: the keys photo with a slow push in, yellow "Closing day" eyebrow,
  "Get Your Keys On Time." and "Then we celebrate, REV Family style."
- He asked me to look up REV's own celebrations. Two web searches found nothing about them, so the ending shows a
  generic keys-and-confetti moment and claims nothing specific. Ask him what the real ones look like.

## Cut 5, same day

Kyle on cut 4: "not bad", speed it up a little, and "I hate the continuous music": mix it up by stage, with a sound
for pre-approval, for contract, for clear to close, and for the finish.

- The 42 s timeline plays in 37 s (`RATE` wrapper at the end of the comp).
- No bed under the story. `stings.py` synthesises three bell stings (ding, a rising "yes", a four-note climb) for
  pre-approved, in contract and clear to close; effects carry the rest.
- Music enters just before "Funded!" (`window.MUSIC_AT`) and `assemble.mjs` cuts the track so its own ending lands on
  the last frame. Bed gain 0.7 since nothing sits under it now.

## Cut 6, same day

Kyle on cut 5: the music makes it "too smooth" and he hates it: "let's get rid of the music". He likes the stage
sounds, wants clear to close to be an excited moment, and said to act like the best marketing person and bring what
clipforge videos do.

- No music at all (`assemble.mjs <picture> none <out>`).
- Cold open on the ringing phone; the logo card at the start is gone (the hook is the action, as in his reels). The
  logo closes the film.
- "Clear To Close!" is now a full-width hit with a burst, the climb sting and a short cheer, then "Funded!" lands
  with a synthesised fanfare and the cheer again (Runway crowd cheer, 5 credits, 285 left).
- About 35.5 s.

## Cut 6 sound pass

Before cut 6 went out Kyle added: "stop doing all the sound effects, the same things". He named the beats that should
make noise: the phone rings, pre-approved, the contract is accepted ("yes"), the clock starts, 21 days later we close.
`window.CUES` is now a hand list only: three rings, a ding, the "yes" sting, a soft tick every half second from
contract to clear to close, the climb, then fanfare and cheer at funded. No pops, whooshes, clicks, typing or chimes;
`data-pop` no longer makes sound. Standing rule for this project: one sound per story beat, nothing decorative.

## Cut 6 sound pass 2

Kyle on the ticking-and-cheer mix: "the most annoying sounds of the entire world... just make it flow like a smooth
video... all the sounds aren't bad." Ticking and cheer removed, the synthesised ring replaced by 1.25 s of a soft
Runway marimba ringtone (2 credits, 283 left), the bell stings dropped an octave with fewer overtones and a slower
attack. Six cues in all. Lesson: repeating sounds (ticks, pops on every card) are what he hears as annoying.

## Cut 7: rebuilt as a commercial

Kyle on the quiet cut: "too choppy... too smooth... too boring", "make this a new commercial that I can sell to Rev
Mortgage", "act like you're a marketing genius", and mid-build: "the pictures are boring".

- Structure: hook ("Every Loan. One Screen."), the story, a three-beat promise ("No Retyping. No Chasing. No
  Surprises."), Clear To Close, Funded, keys, and a close with a call to action ("Let's Build It", "Built by a REV
  loan officer").
- Cut to music: a 34 s stomp-and-clap track from Runway (12 credits) measured at exactly 120 BPM with beats on the
  grid, so one bar is 2 s. `MAP` at the end of the comp remaps output time to the old source timeline, one story beat
  per bar (two bars for the plain-words conditions). The track's first 8 s are much quieter than the rest (about
  -28 dB against -16 dB), so the mix lifts them by about 7 dB.
- Pictures: a full-bleed photo behind every beat with a slow push in and a dark wash (six new Runway stills, 24
  credits: the agent on the phone, intake, the approved couple, signing, the processor, the underwriter), with the
  panels as frosted glass on top (`backdrop-filter`).
- Sound on top of the track: ringtone, ding, "yes", the climb. Credits left: 247 of 320.

## Cut 8: the veteran version

Kyle on cut 7: "Not bad", but it missed the audience: the owners he is pitching are veterans, the company mostly does
VA home loans, REV should read as "Reach Every Veteran", and it needs Texas.

- Hook is now "Reach / Every / Veteran." on three beats with R, E and V in blue.
- The buyer is Marcus Hale, a veteran on a VA Home Loan with $0 down, $485,000, in San Antonio. Conditions name the
  DD-214 and the Certificate of Eligibility; the underwriter sheet uses VA shorthand (COE, NOV, MPR, residual income).
- Six photos regenerated with one consistent veteran couple, Texas brick ranch homes, live oaks and a flag on the
  porch (26 credits, 221 of 320 left). "Funded!" sits left so it clears their faces.
- Keys scene says "Serving those who served." (from the REV voice guide). End card: "Reach Every Veteran. Built by a
  REV loan officer."
- Kyle is not a veteran; nothing in the film says he is. One phrase in his note did not transcribe ("and say dammit").

## Cuts 9 and 10, and where the session ended

- Tagline: Kyle asked for "Until you are home" as the closing line (the design system's badge reads "HOME UNTIL YOU
  ARE"). End card is now "Until You Are Home." with "Let's Build It".
- He called the pasted underwriter approval turned into plain words "my biggest sell so far", readable by the loan
  officer, the processor "or even the homeowner". Added a four-second beat: the borrower gets the same list as a text.
- Then a new story for the open: a Marine or sailor gets orders, the family packs and comforts each other, they arrive
  in San Diego, and the commercial begins. Four opening stills plus new found/keys stills were generated with the
  earlier couple as a reference image so the same people run through the film (28 credits, 195 of 320 left). The story
  moved from San Antonio to San Diego, $760,000; conditions ask for a Statement of Service (active duty), not a
  DD-214. He is shown off duty in an olive t-shirt and dog tags on purpose: generated uniforms get insignia wrong and
  the audience is veterans. The Texas stills are kept in `img/texas/`.
- 46 s. Music is the same track spliced on bar lines to length (`hype_d.mp3`), original quiet intro under the family.
- His last notes before signing off, not yet acted on: "this is for a CRM, not a video", "I want some better looks,
  some brand Mortgage, and some military, just straightforward". He left frustrated with the back and forth. Next
  session: ask which cut he wants to build from before generating anything, keep the CRM screens the hero, and make
  the look plainer and more squarely REV (less glow, less story).
