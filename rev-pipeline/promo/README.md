# Walkthrough video for the owners

A screen recording of the prototype (`../index.html`) being used, with captions, a title card and an end card.
Nothing in it is drawn separately: if the prototype changes, record again.

- `rec.js` — drives the prototype in headless Chromium and saves one frame at a time (1920x1080, 25 fps) into `fr/`.
  The scenes, captions and card wording are at the top of the scenes list. `node rec.js <scene>` records one scene.
- `make.sh` — records everything and encodes `rev-pipeline-walkthrough.mp4`. Pass a music file for a quiet bed, or
  nothing for a silent cut. The music file and the MP4 are not in the repo.
- `page.html` — the delivery page (https://claude.ai/artifact/3JEW4F7LXgTJWCt3GrYbg4). The `/_blob/...` addresses in
  it are that page's own uploads; after a new render, upload the new MP4 and poster and swap them in.

Run it where `require('playwright')` finds a browser; in a cloud session copy this folder next to a copy of
`index.html` in the scratch folder, because the repo's own Playwright is a different version.

Rules Kyle set: nothing in the video that the prototype cannot do, sample data only, and the cards say it is a
prototype and not a live system.
