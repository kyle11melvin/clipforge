# 2026-11-30 — REV Pipeline clickable prototype

Not an Instagram post. After the commercial (see `2026-11-30-rev-pipeline-commercial.md`) Kyle said "I like the
promotional video but what are the actual markups of the CRM? I need some actual UI design and see how it flows."
This session built that: a clickable prototype of a team CRM for his company, for him to text to the owners and
managers. All data is made up. Nothing from his real book, his Bird Dog, or the production Morning Report is in it.

- `rev-pipeline/index.html` — the whole prototype, one self-contained file, no build step, no saved state.
- `rev-pipeline/DESIGN.md` — the look, the rules, and what he approved and rejected. Read it before changing anything.
- Live copy: https://claude.ai/artifact/TzTLmqXgctK4ocdF8fxUJK (shared "anyone with the link"). The artifact is the
  same file without the `<!doctype>` / `<head>` / `<body>` wrapper; to republish, strip the wrapper so the file starts
  at `<title>` and publish to that URL.
- `.claude/skills/impeccable/` — the Impeccable design skill, installed at his request. Its hook is limited to
  `rev-pipeline/` by `.claude/hooks/impeccable-crm-only.sh`, so it stays out of the video work.

## What is in it

Three roles behind a demo switch: loan officer (Today, Pipeline, People), processor (Today, Board), manager (Branch,
Morning Report). Reports, Settings and Sign out are in the menu.

- Pipeline board from Lead to Clear To Close. Cards show name, amount, loan type and one pill. Drag a card with a
  mouse, or tap it. A forward move asks for a follow-up; moving to In Contract asks for the address, appraisal
  contingency, loan contingency and close of escrow, and fires confetti (so does Funded: REV shoots confetti guns at
  office signings).
- Loan file: paste the underwriter's approval and get a "Borrower version" of the conditions, an "Email to client"
  that opens his mail app with the borrower's address and the needs list, a thread between loan officer and processor
  with tagging, the loan story, key dates, and a text and an agent update that write themselves.
- Client card pop-up from any name: next step, log a touch, follow-up, mark lost with a reason and reopen.
- Today: call list, tasks with a jot line, and a five-week closing calendar.
- Manager: branch numbers, a drill-down per loan officer, and the Morning Report with flags and an email export.

## What Kyle said, in order, and what it changed

- "Is there anything else you'd use for just a demo or prototype?" He wanted additions to the prototype, not another
  video. Asking that twice was the signal.
- Colours and fonts "a little off": the design system artifact disagreed with gorevmortgage.com. The live site won.
  Then "a little less neon or green... more black".
- Reminders as a top tab, the numbered 1 to 9 demo strip, the client card as its own tab: all removed.
- "I don't wanna overload anyone... too many features and too many tabs, and people stop using them." This became the
  main rule. Five tabs went to three, settings and reports were cut back, two loan-file panels merged.
- "Imagine someone that's never used it before": every card and loan file now opens with a Next step box, and every
  stage move has a Back button.
- "Ball is with Marcus" became "Owner: Marcus". "Plain words" became "Borrower version" (he picked it from five).
- From Bird Dog he asked for: the + New menu, creating an agent from the referring-agent box, the jot line, mark
  lost, drag and drop with a follow-up prompt, a date box that opens the calendar anywhere you click.
- He tested a real underwriter PDF paste and most conditions came back as a placeholder. The reader was rebuilt
  (wrapped lines, numbered and headed formats, about forty condition types, a labelled fallback). It is still pattern
  matching; in a real build a model reads the approval.
- Post-it notes for jotted tasks: mocked, he agreed to leave them out. Contingency dates on the calendar: left off.
- "It worked. It popped up on my Outlook": the mailto hand-off for the client email. He then asked for the signature
  line to be dropped because Outlook adds his.

## Audits

Impeccable's audit, critique and optimize passes drove the phone work: a slim header, stacked cards instead of
tables, 44 px tap targets, focus handling in pop-ups. The last full pass covered 28 screens at phone and desktop size
with no script errors, contrast failures, small tap targets or overflow. Tested in headless Chromium and a simulated
phone only; not on a real iPhone.

## 2026-12-01

Kyle asked whether a task assigned to the processor shows up on its due date. It shows up at once on both lists, with
a due label; he agreed that is right and asked for grouping. Tasks are now grouped Today, Upcoming and Done. The
runway branch (two VA-limit commits) was merged into main at his request.

Later on 2026-12-01, from his iPhone: tapping the referring agent box zoomed the page, and "Create Jack" only
dropped the name in. He sent a screen recording of Bird Dog doing it properly, and that is what was copied (see
DESIGN.md). He also wanted Back on the left and the forward move on the right on the client card. Key dates now show
the calendar date beside the days left. He had taken the prototype for a working multi-user CRM; it is not, and
delivery messages should say so each time.

Before a 1 PM demo on 2026-12-01 he asked for the day to read Tuesday, December 1 and for the greeting to say good
afternoon by then. The prototype now uses the viewer's real date and time of day, and shifts all sample dates to match.

The same morning he asked for more tasks on Today and more deals in the pipeline so it would not look empty, and for
the paste-approval box to open empty so he could paste a real approval in front of the room.

He then sent the real approval he planned to paste live (text and PDF). It parsed into all 48 conditions but about
twenty got a generic or wrong match, so rules were added for condo insurance, credit letters, closing limits, title,
escrow and compliance items. The document was used from a private scratch folder only and is not in the repo.

## More refinements, 2026-12-01 and 12-02

The demo planned for 1 PM on 2026-12-01 did not happen; as of 2026-12-02 Kyle is still trying to get a time with
the owners and is considering sending them the link first. He kept refining in the meantime. The pattern in these
requests: wherever the prototype and Bird Dog differ on how something is entered, he wants Bird
Dog's way. The rules are in `DESIGN.md`; this is what he asked for and why.

- "Can we make these cards bigger?" on a wide monitor: the page was a narrow strip. It now runs to 1520 px with
  larger board cards from 1400 px up.
- Log a touch takes an optional note. A buyer's card shows the referring agent's name and phone, as in Bird Dog.
- He entered a test lead and found none of the deal details on the card, no way to edit, and a Copy button beside
  "Not on file". The card now keeps the deal, has Edit on Contact, and pre-approving no longer resets the amount.
- "I just want to copy Bird Dog exactly" for the lead form's More details, after disliking a free-text "Looking in".
- More confetti. And after saving contract dates he should land on the loan story, since writing it for the
  processor is his next step.
- Arrow keys and Enter in search, with the person whose name matches ranked first.
- Loan file layout: key dates into the empty top right of the header, Threads (plural) beside Conditions.
- Listing agent and title company on the loan file, and an optional builder, because the company does a lot of
  builder business. He supplied the company's Builder Partners flyer and approved using the real builder names, with
  a made-up sales rep on each builder's contact card.
- Agent and builder boxes as type-to-search with a Create option, not a native dropdown, and agent names on the
  loan file opening their cards.

The audit after these covered 35 screens at phone and desktop size with no errors, contrast failures, small tap
targets or overflow, and it caught two real bugs on the way: the calendar's same-day list ran off a phone screen on
some weekdays once the demo used the real date, and an open suggestion list covered the field below it.

His real approval text is still in this session's private scratch folder and was never committed. Nothing from it,
from his Bird Dog screenshots or from his screen recording is in the repo.

## Walkthrough video for the owners, 2026-12-02

Kyle asked for a promo video to send the two owners, with nothing in it the prototype cannot do. It is a screen
recording of the prototype itself (74 seconds, 1080p, captions, a quiet music bed): Today, drag to In Contract, the
loan story and handoff, the approval reader on the sample approval, a tagged thread, the manager view. The title and
end cards and a corner tag all say prototype and sample data. Delivered on a private page,
https://claude.ai/artifact/3JEW4F7LXgTJWCt3GrYbg4, which he has to share before the owners can open it. The video
file is not in the repo.

## Prospects and Active, 2026-12-03

One of the owners already runs his team on two Planner boards, prospects and in contract, with a checklist on every
card. Kyle asked to talk through whether ours could be customised that way, then said "let's give it a shot, I want
to see what it looks like." Built: a Prospects / Active switch on the Pipeline tab, a finer Active board with the
items count on each card, and stage renaming in Settings. Advice given and not yet tested with him: do not let each
user build their own tabs, keep fixed milestones under team-named stages. The walkthrough video was recorded before
this and still shows the single six-column board. Rules are in `DESIGN.md`.

Kyle then said the video does not need updating, so it stays as recorded. Its page got a large play button the same
day because, paused, it read as a screenshot ("is it obvious enough that this is a video?"). The recorder is in
`rev-pipeline/promo/` so the video can be re-cut later; the MP4 and the music are not in the repo.

The audit after this change covered 37 screens at phone and desktop size, including the Active view and a board with
long renamed stages: no errors, contrast failures, small tap targets or overflow. Not checked on a real phone.

## Pre-approval letter, 2026-12-04

Kyle asked how hard it would be to generate a pre-approval letter from a borrower card, like a builder he already
has on Netlify. The session could not open that site (network policy), so he sent three screenshots and the feature
was built from those. Details are in `DESIGN.md`. Checked in a test browser at phone and desktop size and as a
printed PDF (one page). Not checked: Print from inside the Claude page on his phone, which may be blocked there.

Later on 2026-12-04 the letter got the VA funding fee (exempt or not, first or subsequent use; Kyle confirmed the
lower rates with a down payment) and the FHA upfront premium in the loan amount. He then asked to drop "Call next"
from the home screen: the team does not follow the coaching system Bird Dog was built around, and he wants no
learning curve. Home is now tasks and the closing calendar, with suggested calls arriving as tasks. The walkthrough
video still shows the old home screen and the single pipeline board.

He followed with: closed deals on an agent's card should open the client's card, and past clients should have a
place on the pipeline with automatic touches at 1, 3 and 6 months, then the home anniversary and a mortgage review.
Both built; Past clients is a third view on the Pipeline switch. He also had the Realtor call rhythm taken out of
Settings. The direction across the whole day: fewer things to learn, and the system does the remembering.

## Still open

- GitHub Pages for a link without the Claude bar needs Kyle to switch Pages on in the repo settings; never confirmed.
- This repo is public, so the prototype and the commercial are public. He has not asked to move them.
- He asked whether this would really work for a company of about 57. The answer given: the handoff side is the
  strongest part; the risks are double entry against the loan origination system, loan officers guarding their
  book, and who supports it. Suggested pitch: a 30-day pilot with the top producer's team, contract to close only.
- Channel and Lead source options on the lead form are still the prototype's own, not Bird Dog's.
- Prospects and Active is a trial. Kyle has seen it described but has not reacted to it yet, and the owner it was
  built for has not seen it. Stage renames do not reach the loan file's progress bar or the reports.
- The owner's Planner columns hold 200 to 400 cards. A list view with filters for prospects is the real gap.
- `PRODUCT.md` for Impeccable (`/impeccable init`) was never written.
- Bird Dog's "+ New" menu shows one item labelled "undefined" (the paste-a-lead entry). Seen in his screenshot,
  reported, not fixed; that is the other repo.
- Feasibility, as told to him: this would be a new app, not Bird Dog extended. A pilot is four to six weeks of
  evening sessions; the hard parts are ownership, company IT and compliance, and adoption, not the size of the team.
- Processor board cards (2026-12-04): Kyle said the board "does not look very clean" and asked what a processor needs
  on a card. Now one fact per line: name, closing date, loan type, loan officer, builder, what is left to clear, who
  has the file. Columns sort soonest closing first and the dollar totals are off the headers. Rate lock expiry was
  offered and not built (no lock dates in the sample files).
- Processor Today and VIP (2026-12-04): he asked whether the processor's Today screen needed the same tidy-up. It
  did: now tasks plus a "Closing next" list, the table is gone. Rate lock stays off until a loan-system connection
  ("I don't see them doing that" by hand). He asked for "VIP (builder, title, home insurance etc.)" in "+ New":
  added as a contact type with a VIPs filter in People that also holds the builders. Not yet reacted to.
