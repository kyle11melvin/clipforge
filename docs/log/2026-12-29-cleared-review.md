# 2026-12-29: Cleared, the standalone approval reader

Kyle dropped the CRM route ("They're not gonna go for the CRM") and only wants to show the owners the approval
reader: paste a conditional approval, get borrower-worded requests with a title and copy buttons. That is the
private **Cleared** artifact (not in this repo; edit it in place with `edit_version`, never from a local copy).

## What changed on Cleared today

- Blank start; the made-up sample loads only on request. Removed the "Next" bar, "Watch these first" and
  "Copy note to underwriter" at his request. Do not bring them back.
- "Email [name]" per borrower: congratulations, conditionally approved, the list of items, with Copy email and
  an "Open in my email" mailto link (opens the default mail app). He sends it after everything is in the portal,
  so the email lists every open item and that is intended.
- Ran `impeccable critique` (25/40). He picked: guided copy sequence (Copy title, then Copy request, then Mark
  In portal), cards drop under an "In portal" divider with a confirmation, letter and email pop-ups keep what was
  typed, sample numbers cleaned up, labels by section, small readability fixes. He kept the "Everyone else" tab.
- Not done, offered: remembered-email-free ideas from the review's "add" list (a how-it-works line, a finish
  moment), cutting the "Document" tag and the progress bar.

## Checks

The fixes were run on a hand-copied local copy with the made-up sample at 390 and 1440 wide: no errors, no
overflow. Reading a real approval and the PDF drop cannot run in a session (they need his Claude sign-in).

## Polish pass (same day)

`impeccable polish`, look kept as is: copied buttons get a teal check, the card that moves to In portal flashes
teal where it lands, pop-ups ease in, buttons respond to press and hover, the empty screen has more room and one
button instead of two, the phone header block is shorter, form edges are easier to see. Tested on the local copy
with the made-up sample at 390 and 1440; the live page was not opened from the session.

## Card slide (genjutsu cast, same day)

Thesis Kyle approved ("sounds good just build it"): marking a card In portal slides it down under the divider
while the next card slides up, 320 ms, using the browser's View Transitions API. No library. Falls back to the
jump plus teal flash where unsupported; nothing slides with reduced motion on. Checked in Chromium on the local
copy only; frame rate on his devices was not measured.

## Status switch removed, page shared (same day)

Kyle called the To send / In portal / Received switch redundant. Replaced with one button per state: guided
buttons end in "Mark In portal"; an In portal card shows "Mark received" and "Move back"; a Received card shows
"Move back"; "Everyone else" cards show "Mark sent". Kyle made the Cleared page public to demo it to another
loan officer, so every later edit needs `shared_live: public`.
