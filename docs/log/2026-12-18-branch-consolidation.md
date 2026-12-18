# 2026-12-18 — Branch consolidation

Not a video session. Kyle asked for each repo's CLAUDE.md to be brought up to date so sessions stop starting cold.

## What was wrong

`main` sat at 2026-12-07 while twenty `claude/*` branches (2026-10-08 → 2026-12-14, about 70 commits) held work
it never got: posts and their logs, `src/edl.mjs` (multi-take assembly), `src/graphics/slides.mjs` (carousel
stills), `render.mjs --stills/--mode`, the Logo.dev MCP config, and a month of Kyle's rules. The 2026-11-21
skills restructure was written from `main`, so those rules never reached the skills either.

## What was done (branch `claude/consolidate-2026-12-18`)

- Merged all twenty branches, oldest first. `CLAUDE.md` conflicts kept the current file (the old branches
  predate the skills split); each old branch's additions were read and the ones still standing were folded in.
- `render.mjs`: both sides kept (`--alpha`, `--workers` from main; `--stills`, `--mode` from the branch). A
  carousel probe of `graphics/buydown-cm` and a plain probe of `graphics/siri-post` both rendered.
- Two sessions had written `2026-10-20-switchboard-convergence.md`; the second is now
  `2026-10-20-switchboard-convergence-composition.md`.
- Rules folded in: NMLS/cell/email/disclosure never on a slide or video (replaces the old keep-the-disclosure
  rule, also in `docs/claude-project-instructions.md` — paste that into the Coastal Money Project); no AI photo
  on a hook slide; carousels as stills; always draft a caption; re-render old videos instead of saying they are
  gone; keep-and-ask on ambiguous "cut it"; one tap per line for setup steps; cover headline inside the 1:1;
  multi-take EDL, skin-tone grade and unspoken-CTA notes (talking head); no hand-drawn clip-art and the Asher /
  Maverick names (meme); carousel, Project-brief and Switchboard sections (graphics); two review checks.
- Superseded and left in the logs only: Figtree captions, pip cards at the top, "no cards over the footage".

## Open

- `IMG_8106.mov` (25 MB, the Siri post's source footage) removed from the tree at Kyle's say-so; he has it on his
  iPhone. It is still in git history. Re-rendering the Siri post needs the clip sent again.
- NMLS rule restated by Kyle: never on a slide or in a video unless he asks; his profile carries it.
