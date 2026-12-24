---
name: REV Pipeline prototype
description: A clickable team CRM prototype for a mortgage company, in the look of gorevmortgage.com.
colors:
  ground: "#0A0B0B"
  ink: "#FFFFFF"
  muted: "#A9ABAE"
  line: "rgba(255,255,255,.16)"
  glass: "rgba(255,255,255,.055)"
  teal: "#48C8D0"
  teal-light: "#9BE6EA"
  charcoal: "#414042"
  red: "#C13021"
  yellow: "#E5BD13"
typography:
  display:
    fontFamily: "Anton, 'Arial Narrow', Impact, sans-serif"
    fontSize: "clamp(34px, 5.6vw, 60px)"
    fontWeight: 400
    lineHeight: 1.02
    letterSpacing: "0.01em"
  panel-title:
    fontFamily: "Anton, 'Arial Narrow', Impact, sans-serif"
    fontSize: "19px"
    fontWeight: 400
    letterSpacing: "0.03em"
  body:
    fontFamily: "'Nunito Sans', system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.45
  label:
    fontFamily: "'Nunito Sans', system-ui, sans-serif"
    fontSize: "10.5px"
    fontWeight: 600
    letterSpacing: "0.12em"
  script:
    fontFamily: "'Mr Dafoe', 'Brush Script MT', cursive"
    fontSize: "clamp(26px, 3.4vw, 38px)"
    fontWeight: 400
rounded:
  card: "12px"
  panel: "18px"
  pill: "999px"
spacing:
  gutter: "16px"
  panel-pad: "18px"
  stack-gap: "16px"
components:
  button-primary:
    backgroundColor: "{colors.teal}"
    textColor: "#000000"
    rounded: "{rounded.pill}"
    padding: "9px 18px"
  button-quiet:
    backgroundColor: "rgba(255,255,255,.12)"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "9px 18px"
  panel:
    backgroundColor: "{colors.glass}"
    rounded: "{rounded.panel}"
  pill-flag:
    backgroundColor: "{colors.red}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
---

# REV Pipeline prototype

Read this before changing `index.html`. It records what Kyle approved and rejected, so the next change starts from
the same place. All data in the prototype is made up; keep it that way.

## Overview

A clickable prototype of a team CRM for a mortgage company: loan officers work leads, realtors and clients; processors
carry files from contract to funding; a manager sees the branch. One self-contained HTML file, no build step, no saved
state. A refresh resets it.

It is shown to company owners and managers, mostly on phones, to win a pilot. It has to look like a finished product
and never show a dead button. The look is matched to gorevmortgage.com, sampled from Kyle's screenshots. The REV
Mortgage Design System artifact says Electric Blue and Outfit / Chakra Petch / Poppins; the live site disagrees, and
the site wins here.

The features Kyle calls the strongest:

1. Paste the underwriter's conditional approval and get conditions in plain words, sorted by who owes them.
2. The thread on the loan file between loan officer and processor, with tagging.
3. The loan story (income, credit, liabilities, assets, other) the loan officer writes for the handoff.
4. The manager's Morning Report, replacing a daily emailed spreadsheet.

## Colors

### Primary

Teal `#48C8D0`, only on things you act on or read first. Type on teal is black, including the @name tag inside your
own thread messages (black, bold, underlined).

### Secondary

Red `#C13021` only for overdue or flagged. Yellow `#E5BD13` only on Tier A / Realtor tags and a missing closing
disclosure.

### Neutral

Near-black ground `#0A0B0B`, a solid black top bar, white ink, grey `#A9ABAE` for secondary text, charcoal `#414042`
for neutral pills. Kyle asked for "a little more black" and "less neon or green".

### Named Rules

- A flag is never colour alone on a phone: the Morning Report cards spell it out ("Lock expires 12/1/2026").

## Typography

Anton, uppercase, for headlines and panel titles. Nunito Sans for everything else. Mr Dafoe for one script line per
screen at most. These are best matches by eye to the site, not confirmed as its exact fonts. Small labels are Nunito
Sans, uppercase, tracked.

## Layout

- Desktop: top bar with logo, tabs, search, bell and the demo role switch; then panels in a two-column grid.
  The page is up to 1520 px wide (Kyle on a wide monitor, 2026-12-01: "can we make these cards bigger?"). From
  1400 px up, board cards use larger type and padding; smaller laptops keep the compact card.
- Phone (700 px and under): one slim row (logo, search, bell, menu), then the tabs. The role switch, Settings and
  Sign out live in the menu. Every tab must fit the row without scrolling.
- Phone tables that matter become stacked cards (processor files, turn times, processors, Morning Report).
- Phone boards show one stage per screen width with the next one peeking, snap between stages, and carry a row of
  stage buttons above for jumping.
- The loan file on a phone has a sticky jump bar: Conditions, Thread, Text to borrower, Agent update, Key dates.
- Anything tappable is at least 44 px tall on a phone.

## Elevation & Depth

Dark frosted glass panels with a light top edge and a deep, offset drop shadow. A faint teal glow sits on the hero
panel and primary buttons only. Kyle asked for the glow and the glass; do not strip them as "AI look".

## Shapes

Panels 18 px, cards 12 px, buttons and pills fully round. The eyebrow tag on hero panels is a square teal block.

## Components

### Buttons

Primary is teal with black type. A light sheen sweeps across primary buttons once when a screen opens, then stops
(Kyle, 2026-11-30: "have it do it once"). Quiet buttons are translucent white with a hairline.

### Cards / Containers

Panels have a title row (Anton title, small teal note, action on the right) and a body. Board cards lift on hover.

### Navigation

Tabs are tracked uppercase with a teal underline on the current one. A loan file always has a Back button that names
where it returns to, and an X.

### Pop-ups

Tap any person's name anywhere and their card pops up. The one exception is the pipeline: a buyer who already
has a loan file (in contract or later) opens the loan file, and the file has an "Open client card" button. On the
card, "Open loan file" is the first button and the Loans panel comes first. Close with the X, a tap outside, or Escape. When one opens,
focus moves into it and the page behind is inert; when it closes, focus returns to what opened it.

## Do's and Don'ts

### Do:

- Every stage move can be undone: the client card and the loan file both carry a "Back to <previous stage>" button.
- The client card and the loan file open with a "Next step" box: one sentence on what to do now and what the
  button does, written for someone who has never used it (Kyle, 2026-11-30: "imagine someone that's never used it").
- In Contract moves forward only by "Hand off to processor", which creates the processor's task and notification.

- Give anything meant to be pasted elsewhere (borrower text, agent update, morning report) a Copy button.
- Give forms that open inline a visible Cancel.
- Use the company's own milestone names: Processing, Underwriting, Conditional Approval, Resubmittal, Clear To
  Close, Docs Sent, Sent To Closing, Funded.
- Keep table rows that open something reachable by keyboard (tabindex, Enter).
- Any box that suggests names as you type (search, referring agent) takes the arrow keys: Down and Up move a teal
  highlight, Enter picks it (or the first result if nothing is highlighted), Escape closes the list. A person whose
  name matches ranks above people who only mention that name.

### Keep it small (Kyle, 2026-11-30: "there's too many features and too many tabs, and people stop using them")

- Loan officer has three tabs: Today, Pipeline, People. People holds clients and realtors behind one filter; the
  realtor call list is the Realtors filter. Processor has two tabs, manager has two.
- Reports, Settings and Sign out live in the menu, not in the tab row.
- Only Today, the processor's Files and the manager's Branch and Morning Report open with a hero panel. Every other
  page opens with a plain title and its one button.
- Settings show only what that person can change. Branch-wide reminders appear for the manager only.
- The loan file has one "Updates to send" panel (text to the borrower, update for the agent) and no Team panel; the
  team is one line under the owner.
- The client card has one "Log a touch" button. It opens Call / Text / Email, an optional note and "Log it"; the note
  becomes the history line. Enter in the note logs it.
- A buyer's card shows who referred them at the top of Contact, as in Bird Dog: the agent's name (opens their card),
  phone and a Copy button. A past client who referred them is labelled "Referred by".
- The conditions toggle reads "Borrower version" and "Underwriter's". Kyle dislikes "plain words"; do not use it in the UI.
- Say "Owner", never "ball" ("Owner: Marcus"). Say "2 of 5 received", not "2 of 5 in".
- Before adding a feature or a tab, find something to remove.

### Borrowed from Bird Dog (Kyle, 2026-11-30)

- "+ New" is a menu: Lead, Pre-approved buyer, Realtor, Past client, Paste a lead email. The form follows the type.
- The referring agent box follows Bird Dog (Kyle sent a screen recording, 2026-12-01). It only shows when the channel
  or lead source is "Agent referral", or when it already holds a name. Picking the lead source sets the channel.
- Typing an agent who is not on file offers "Create <name> · Add as a new contact". Tapping it opens a small form in
  place: Name, Type (Realtor or Past client), Tier, Phone, Email, Brokerage / company, then "Create & select". Enter
  in that form creates the contact; it never submits the lead behind it.
- The Tasks panel starts with a jot line ("Jot it down so you don't forget"). It adds a task for today and links it
  to a person when a first name in the text matches exactly one.
- A lead, buyer or in-contract file can be marked lost with a reason; the record is kept and can be reopened.
- On the loan officer's pipeline, a card can be dragged to another stage with a mouse. A forward move opens a
  follow-up prompt (what's next, when, or "No follow-up needed"). Stages past In Contract belong to the processor.
- Confetti fires from both bottom corners, in brand colours, when a buyer goes In Contract and when a loan is Funded.
  REV fires confetti guns at office signings. It is skipped for people who ask for reduced motion.

### Pipeline cards and contract dates (Kyle, 2026-11-30)

- A loan officer's pipeline card shows only: name, loan amount, loan type, and one pill. Before contract the pill is
  the next follow-up; from contract on it is the close of escrow date and days left. Conditions counts stay in the file.
- After the loan officer saves the contract dates for a new contract, the loan file opens on the Loan story tab with
  the form ready, because that is the next thing he does before handing off (Kyle, 2026-12-02). "Skip for now" stays
  on the pipeline, and editing dates later does not move him.
- Moving a buyer to In Contract opens a "In contract" sheet for the property address, appraisal contingency, loan
  contingency and close of escrow. Those dates drive the closing clock and Key dates, and "Edit dates" reopens it.
- The follow-up prompt offers five quick choices or a picked date.
- A suggested value is shown as faded placeholder text, never pre-filled (Kyle, 2026-12-02: having to delete it
  first is "kind of annoying"). Leaving the box empty uses the suggestion; typing replaces it. The cursor starts in
  the box.

### The approval reader (Kyle tested a real PDF paste, 2026-11-30)

- The prototype reads a pasted approval with a fixed list of about 70 patterns. On 2026-12-01 Kyle supplied a real
  48-condition approval and the list was tuned until every condition got its own wording and the right owner
  (Borrower, Processor, Title, Escrow, Agent, Insurance agent, Loan officer). None of that document is in this repo. It handles numbered lists ("1. ..."),
  the "001 PTD - ..." style, wrapped PDF lines, and "Prior to docs / funding" headings.
- A condition with no matching pattern is never shown as a placeholder. It shows the underwriter's wording in
  sentence case with the note "Underwriter's wording, tidied. Check it before sending."
- In the real build this step is done by an AI model reading the approval, not by patterns. Say so when asked.
- The client email switches to each item's short name when the borrower owes more than eight things, because a long
  email will not open from a link on Windows. If it is still too long, the message is copied to the clipboard.
- Every condition stays on the loan file, because the processor clears all of them. A list longer than eight gets
  owner filters (Everything, the borrower by first name, Our team, Title and escrow, Agent and insurance) so a loan
  officer can see only what the borrower owes. Short lists show no filters.
- The client email and the borrower text only ever list conditions the borrower owns and has not sent.
- Never paste text from a real approval into this repo. Test with made-up conditions in the same format.

### Closing calendar on Today (Kyle, 2026-11-30)

- Today's right column ends with a "Closings" mini calendar: five weeks from this week, today outlined, closing days
  filled teal and tappable, a count badge when two close the same day. The same closings are listed under it with
  date, name and days left. It replaced the one-line "Closing next" row; it is not an extra panel.

### Tasks (Kyle, 2026-12-01)

- A task assigned to someone appears on their list at once, with its due label and a bell notification, and stays on
  the assigner's list marked "With <name>". Nothing is hidden until its due date.
- The list is grouped Today, Upcoming (soonest first), Done. The prototype's clock never moves, so a "Tomorrow" task
  never rolls over; in a real build it would, and would turn red when late.

### Phone details (Kyle on his iPhone, 2026-12-01)

- Every input, select and textarea is 16px on a phone. Anything smaller makes iPhone Safari zoom in on focus.
- Stage moves come as a pair: Back on the left, the forward move on the right, on the client card and the loan file.
  On a phone the two share the row equally. Arrows never wrap onto a line of their own.
- The tag on a client card and the pill in People show the real stage ("Home Shopping"), not the stored type.

### The demo's clock (Kyle, 2026-12-01, before a 1 PM demo)

- "Today" is the viewer's real date. The sample data was written against Monday, November 30, 2026 and every date in
  it shifts by the difference, so Marcus always closes nine days out. New history lines are dated today.
- The greeting follows the viewer's clock: Good Morning before noon, Good Afternoon until 5 PM, then Good Evening.
- Write new sample dates as an offset from today (`md(n)`), or as a "Mon D" label inside the sample data, which the
  load-time pass shifts. Do not hardcode a weekday or a date into a heading.

### Demo data and the paste box (Kyle, 2026-12-01, the morning of his demo)

- The sample book is deliberately full: five calls, about a dozen tasks, and two to five people in every pipeline
  stage, so no screen looks empty. Every sample person has a card and every sample loan opens. All names are made up.
- On desktop, Today is two balanced columns: calls and the closing calendar on the left, tasks on the right. On a
  phone the order is calls, tasks, calendar.
- "Paste approval" opens an empty box with the cursor in it, because he pastes a real approval live. A small "Use a
  sample instead" link fills the made-up one. Nothing pasted leaves the browser.

### What a new lead keeps (Kyle entered a test lead and checked the card, 2026-12-01)

- The lead form's "More details" copies Bird Dog field for field (Kyle: "I just want to copy Bird Dog exactly"):
  Target price / budget, Looking to buy by (date), Est. loan amount, Quoted rate, Purpose, Loan product, Their agent,
  Their brokerage, Their office, Deal / file notes. There is no free-text "Looking in" field. The card's Edit form
  uses the same set.
- Everything typed into the new-lead form shows on the card. Purpose, product, loan amount and area appear under
  Loans ("VA purchase · $650,000 · Not yet pre-approved · looking in Texas") with the deal notes beneath. Deal notes
  never go into Relationship notes, which are for personal details.
- Marking a lead pre-approved keeps the amount and product that were entered; it does not reset them.
- Contact has an Edit button on every card: name, phone, email, plus the deal fields for a buyer not yet in contract,
  or brokerage and tier for a realtor. A missing phone or email shows "Add", never a Copy button.

### Loan file layout on desktop (Kyle, 2026-12-02)

- Key dates sit in the header, top right, under the days-to-close clock, with "Edit dates".
- Below the header, Conditions is on the left and Threads on the right, side by side, so both show without scrolling.
  Updates to send is under Conditions. The panel is called "Threads", plural.
- On a phone the order stays Conditions, Threads, Updates to send, Key dates, and key dates are a panel at the bottom.

### Who is on the deal, and builders (Kyle, 2026-12-02)

- The loan file header shows Buyer's agent, Listing agent and Title company. Builder shows only when one is picked.
- All four are set on the "In contract" sheet under "Who is on the deal", and changed later through "Edit details".
- The Builder dropdown lists the company's builder partners by market, taken from its own published Builder Partners
  flyer that Kyle supplied (San Antonio, Houston, El Paso + Las Cruces, Rio Grande Valley). These are company names,
  not people. Sample borrowers, agents and title companies stay made up.
- Kyle approved using the real builder names. Each builder has a contact card like a realtor's, with a made-up
  sales rep, phone and email as the point of contact, a "Deals together" list built from the loans on that builder,
  follow-ups and history. The builder name in the loan file header opens it. People has a Builders filter; "All"
  lists people only. Never put a real builder rep's name or number in the demo.
- Buyer's agent, Listing agent, Builder and the lead form's "Their agent" are type-to-search boxes like Bird Dog's,
  never a long native dropdown (Kyle: "I don't like this drop down"). Typing lists matches in compact one-line rows;
  a name that is not on file offers "Create". The list closes when you leave the field.
- Every agent named on a loan gets a contact card, even when the name was typed without picking, so the names in
  the loan file header always open a card. An agent's card lists the loans they are on.
- A builder deal carries a yellow builder tag on its pipeline card, and the Morning Report filters by builder.

### Tagging people in Threads (Kyle, 2026-12-02)

- Typing @ in the message box opens a list of team members that narrows as you type, with arrow keys and Enter, like
  the agent and builder boxes. Picking one inserts the full name. More than one person can be tagged.
- The list includes one real person at Kyle's request: Matt Stansbury, an owner he is demoing to, shown as "Owner".
  That is the only real individual named in the prototype; it is his name and title only. Everyone else is made up.
  Kyle typed the surname as "Stansbury"; confirm the spelling with him before the demo.
- Tagging the owner notifies the manager view, and the manager posts in a thread as Matt.

### Don't:

- Flat mockups, static option sheets, step-by-step walkthrough screens.
- The numbered 1 to 9 demo strip ("we don't need those").
- A heavy teal wash over the whole screen.
- Reminders as a top tab (it lives in Settings).
- The client card as its own tab (it is a pop-up from any name).
- Animations that loop forever on controls.
- Real names or anything from the production Morning Report.

### Prospects and Active (2026-12-03, a trial Kyle asked to see)

One of the owners runs his team on two Microsoft Planner boards, one for prospects and one for files in contract.
Kyle asked whether ours could do that and whether users could set their own stages. What was built to look at:

- The Pipeline tab has a Prospects / Active switch (`st.pv`). It is one pipeline with two views, not two boards.
  Prospects is Lead, Pre-Approved, Home Shopping and a dashed In Contract drop column; dropping a buyer there runs
  the usual contract flow and the switch lands on Active.
- Active shows the eight real stages from In Contract to To Closing, one column each, with "2 of 5 in" on each card.
  Columns carry a `data-g` group so the drop rules did not change: the loan officer hands off, the processor moves
  files after that.
- Settings has a Pipeline stages panel where each stage can be renamed (`st.sn`, read through `sn()`). The milestone
  under each name is fixed so the manager's reports still add up. Renames show on the two boards only.
- Not built, on purpose: per-user tabs, adding or removing stages, a list view for hundreds of prospects. The owner's
  boards hold 200 to 400 cards a column; a card board will not carry that, and a real build needs a list with filters.
- The owner's screenshots show real borrower names. Nothing from them is in this folder.

### Pre-approval letter from the card (2026-12-04)

Kyle has his own pre-approval letter builder and asked for the same thing from a borrower's card. Built from his
screenshots of it:

- A "Pre-approval letter" button on any Pre-Approved or Home Shopping buyer's card (`lpOpen`, `st.letter`). The sheet
  has the form on the left and the letter on the right, updating as you type. Closing it goes back to the card.
- The form is pre-filled from the card: name, price, loan type, a default down payment by loan type, valid 90 days,
  the referring agent as buyer's agent. "What was reviewed" (application taken, depth of review, the six items) is
  collapsed, since the defaults are right most of the time.
- The price cannot go above the amount on the buyer's card: a warning shows and both buttons switch off. Agents want
  the letter to match the offer, not the maximum.
- The letter is a white document inside the dark app, in the layout and wording of his builder (navy rules, serif
  title, gold underline). That is on purpose: it is a printed page, not a screen of the app.
- "Print / Save as PDF" uses the browser's print with a print stylesheet that shows the letter alone on one page.
  "Email to agent" opens the mail app with the terms written out; a mail link cannot attach the PDF. Either one adds
  a "Letter" line to the card's history.
- The license numbers, phone and email on the letter are placeholders, like the rest of the sample data. His real
  ones and his photo are not in the prototype.
- VA only: a "VA funding fee" choice, Exempt or Non-exempt, as in his builder. Non-exempt adds the financed fee to
  the loan amount and says so under it. A "Funding fee use" choice then appears, 1st use or Subsequent use, as in
  his builder: 2.15% or 3.3% under 5% down, 1.5% from 5% down, 1.25% from 10% down. His builder labels the two
  choices 2.15% and 3.30% only; Kyle confirmed on 2026-12-04 that the lower rates with a down payment are right.
- FHA: the upfront mortgage insurance premium, 1.75% of the base loan, is always added to the loan amount and named
  under it (Kyle, 2026-12-04: "FHA would change the loan amount with the upfront funding fee"). No choice to make.
- Left out: closing cost assistance and contingency from his builder, because their letter wording was not visible
  in the screenshots.

### The loan officer's home screen is tasks and closings (Kyle, 2026-12-04)

"Let's get rid of the theme day in the top left. They don't follow the CORE coaching that we set Bird Dog up for. I
want to keep this simple so people adapt and use it. Not a hard learning curve." The "Call next" panel is gone. Home
is the greeting, one task list on the left and the closing calendar on the right; on a phone, tasks then calendar.

- There is one list to work, not two. A call the system would have suggested arrives as a task marked "Reminder"
  ("Call Tom Reyes, 21 days since you talked"), made by the automatic reminders in Settings.
- "+ New" moved into the greeting panel, since it used to sit on the Call next header.
- Do not bring back a separate call list, a theme day or any coaching structure on this screen. That is Bird Dog's
  job for Kyle; this is for people who will not learn a system.
- Any older line in this file that mentions "Call next" or the call list on Today is out of date.

### Past clients on the pipeline, and closed deals that open (Kyle, 2026-12-04)

- A closed deal listed on an agent's card ("Deals together") opens that client's card, the same card People shows.
  Any loan row whose name matches a person does this; rows with a live file still say "Open file".
- The Pipeline switch has a third view, Past clients (`st.pv==="past"`), after Prospects and Active. Columns are the
  next automatic touch: 1-month, 3-month and 6-month check-in, then Home anniversary and Annual review (`pc` on the
  person, or read from their next follow-up). Cards are not dragged; they move on their own and a task lands on the
  loan officer's day when one comes due. The matching line in Automatic reminders says the same schedule.
- The Realtor call rhythm panel (tier A, B, C days) is out of Settings at his word. Realtor follow-ups still arrive
  as Reminder tasks; nobody sets a rhythm.

### Processor board cards (Kyle, 2026-12-04: "does not look very clean")

The old card ran the loan officer, the count and the builder together in one wrapping line beside the owner tag.
Each card now stacks one fact per line, in the order a processor checks them: borrower, closing date and days left
(teal under 10 days), loan type, loan officer, builder if any, then under a rule what is left to clear ("3 to clear
· 2 of 5 in") and who has the file ("With Underwriter", teal "With you" when it is the processor's). Columns sort
soonest closing first. Column headers carry the count only; the dollar totals were dropped because they wrapped and
a processor does not work by volume. Not on the card because the sample data has none: rate lock expiry.

## Processor Today screen (2026-12-04)

Same shape as the loan officer's home: tasks on the left, a "Closing next" list on the right. The old six-column
table repeated the Board and pushed the tasks below the fold. Each closing row is three lines (name, "Closes Dec 6 ·
in 2 days" in teal under ten days, what is left to clear) and one pill ("With you" or "With X"). Stage and loan
officer live on the Board, not here. A file at Clear To Close or later with no open conditions reads "Conditions
cleared", never "No conditions yet".

Rate lock expiry stays off processor cards until a loan-system connection can fill it (Kyle, 2026-12-04: loan
officers will not type the date in by hand).

## VIP contacts (2026-12-04)

Kyle: add "VIP (builder, title, home insurance etc.)" to "+ New". VIP is a contact type for referral partners who
are not Realtors. The form asks only "What they do" (Builder rep, Title / escrow, Home insurance, Financial advisor,
CPA, Attorney, Other) and Company, then the usual person fields; saving sets a first coffee as the next step.
People has one "VIPs" filter that holds VIP records and the builder companies; there is no separate Builders filter.

## Who a file is waiting on (2026-12-04)

Kyle asked whether the processor screens needed a "current owner" column. Decision: no column; the tag says it.
"Waiting on Underwriter / Title / Closer", "Waiting on borrower" (never the borrower's first name), and "Your move"
in teal when it is the processor's. Same wording on the Board cards and the Today list (`waitTag(f)`); the hero
stat reads "Your move" too. On narrow board cards the tag may wrap to two lines rather than spill.
The loan file's footer line uses the same words in place of "Owner: name", and "Your move" follows whoever is
signed in (loan officer or processor); a manager never sees "Your move".

## A task can be finished where it takes you (2026-12-04)

Kyle: tapping a task on the home screen opens the loan file, "but then on the loan card, there's nowhere for me to
complete the task. I don't want to overcrowd anything." Rule: any screen a task opens must let you tick it. The loan
file and the client card show a "Your task here" strip directly under Next step (`taskStrip(id)`): the same checkbox
as the home list, the task, its due tag. It lists only the signed-in role's tasks linked to that file or person, and
it is absent when there are none. A ticked task stays, greyed, and is ticked on the home list too.

## Days to close badge (2026-12-07)

The ring stays. A version without it (day count, date, colour for urgency) was built and Kyle looked at it and said
"let's go back to the ring". Do not propose removing it again. What he kept from that round: the closing date on a
line under "days to close" ("Wed, Dec 16"), which he said he liked. The ring drains from full at 21 days to empty at
closing; the badge keeps its teal outline at every count.

## Conditions, the Cleared way (2026-12-24)

Kyle: "put Cleared inside the REV Pipeline prototype." Cleared is his separate conditions tool (a private artifact,
2026-12-23) that reads an approval with an AI model. Its screens replaced the loan file's checklist:

- Tabs by who owes it: each borrower by first name (a file can carry a co-borrower, `f.co`, and a condition's `to`),
  then Everyone else, then Everything. A loan officer lands on the first borrower; a processor on Everything. These
  replaced the owner filter chips.
- Each condition is a card (`condCard`): short title, the request in borrower wording, a "For you only" note, the
  underwriter's wording behind a disclosure, Copy title and Copy request for the portal, Edit (title, request, owner),
  and three steps: To send, In portal (Sent for anyone who is not a borrower), Received. Received is still `done`, so
  every count elsewhere is unchanged.
- "Watch these first" (`f.alerts`) and the "All N underwriter conditions are accounted for" line with "Copy note to
  underwriter" sit above the tabs. "Everyone else" groups by owner with "Copy message".
- A Question card has "Write the letter": paste the borrower's answer, get a signed-letter layout to copy.
- The "Borrower version / Underwriter's" switch is gone; the disclosure on each card does that job.
- Updates to send has one "Text to <name>" per borrower.
- The sample two-borrower file is Nora and Daniel Vargas (`F.xnv`), already read, 16 conditions as 20 requests.
- Still simulated here: pasting an approval uses the fixed patterns, and the letter uses the answer as typed. In
  Cleared both are done by the AI model. PDF drop and the removal of private details before reading are Cleared only.
- The live page was edited in place on 2026-12-24 because it had about ten lines the repo never got (published
  2026-12-09). Before the next full publish from this file, read the live page and bring those over.
