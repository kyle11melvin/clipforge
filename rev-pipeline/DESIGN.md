# REV Pipeline prototype: design context

Read this before changing `index.html`. It records what Kyle approved and rejected, so the next change starts from
the same place. All data in the prototype is made up; keep it that way.

## What it is

A clickable prototype of a team CRM for a mortgage company: loan officers work leads, realtors and clients; processors
carry files from contract to funding; a manager sees the branch. One self-contained HTML file, no build step, no saved
state. A refresh resets it.

## Who it is for

Shown to company owners and managers, mostly on phones, to win a pilot. It has to look like a finished product and
never show a dead button.

## Look (matched to gorevmortgage.com, sampled from Kyle's screenshots)

- Ground: near-black `#0A0B0B`, solid black top bar. Kyle asked for "a little more black" and "less neon or green".
- Accent: teal `#48C8D0`, only on things you act on or read first. Black type on teal. Red `#C13021` only for overdue
  or flagged. Yellow `#E5BD13` only on Tier A / Realtor tags and the missing-CD cell.
- Type: Anton, uppercase, for headlines and panel titles; Nunito Sans for everything else; Mr Dafoe for one script
  line per screen at most. These are best matches by eye to the site, not confirmed as its exact fonts.
- Panels: dark frosted glass, 18 px radius, a light top edge, a faint teal glow in the top corners only.
- Logo: the stacked REV / MORTGAGE mark, white.

The REV Mortgage Design System artifact says Electric Blue and Outfit / Chakra Petch / Poppins. The live site
disagrees, and the site wins here.

## Rejected, do not bring back

- Flat mockups, static option sheets, step-by-step walkthrough screens.
- The numbered 1 to 9 demo strip ("we don't need those").
- A heavy teal wash over the whole screen.
- Reminders as a top tab (it lives in Settings).
- The client card as its own tab (it is a pop-up from any name).

## Patterns to keep

- Tap any person's name anywhere and their card pops up. Close with the X, a tap outside, or Escape.
- A loan file always has a Back button that names where it returns to, and an X.
- Anything meant to be pasted elsewhere (borrower text, agent update, morning report) has a Copy button.
- Forms that open inline have a visible Cancel.
- On a phone, tables that matter become stacked cards; wide boards may scroll sideways inside their own panel.
- Stage names follow the company's own milestones: Processing, Underwriting, Conditional Approval, Resubmittal,
  Clear To Close, Docs Sent, Sent To Closing, Funded.

## The features Kyle calls the strongest

1. Paste the underwriter's conditional approval and get conditions in plain words, sorted by who owes them.
2. The thread on the loan file between loan officer and processor, with tagging.
3. The loan story (income, credit, liabilities, assets, other) the loan officer writes for the handoff.
4. The manager's Morning Report, replacing a daily emailed spreadsheet.
