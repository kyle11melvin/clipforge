# 2026-12-03 — Seller-paid single-premium PMI carousel

Brief from the Coastal Money Project: five carousel slides (hook, editorial, numerals, big number, CTA), copy given
slide by slide. Built as stills only, no reel.

- `graphics/seller-paid-pmi/slides.html`: one static 1080x1350 slide per hash (`#1`..`#5`), no `seek`.
  `node src/graphics/still.mjs "graphics/seller-paid-pmi/slides.html#N" videos/seller-paid-pmi/slide-N.png --size 1080x1350`.
- Copy is the brief's, word for word. The CTA slide has no portrait, name, NMLS or disclosure: the brief listed none
  and Kyle adds those himself on social slides.
- Numbers checked: $900,000 loan, $210 a month is a 0.28% annual factor, $10,000 single premium is about 1.11%,
  $24,780 is 118 payments of $210 (about where a 30-year loan at mid-6s reaches 78% of the original value). A $10,000
  credit is well inside the 6% interested-party limit at 90% LTV. The rate and credit score behind the example are
  not stated on the slides.
- Page: "Seller-Paid PMI Carousel" (swipe preview, save button per slide, caption draft with a copy button).

Open: his verdict; whether he wants a reel version; the caption is a draft in his voice, not his.

## Second pass

Kyle: "What do you think would make this better? I'm not set on our styles", then "Can you create the closing
disclosure?" Version two is `slides-v2.html#1..6` (stills `videos/seller-paid-pmi/v2-N.png`): the hook leads with
$24,780, the 01/02 slide carries the whole comparison, a sand slide shows where it lands on a Closing Disclosure,
a new "The catch" slide (not refundable, $10,000 / $210 is about 48 months), and the CTA asks "Did your lender show
you this option?". The copy on slides 1, 4, 5 and 6 is Claude's, not the brief's.

The Closing Disclosure is a drawn illustration in brand type (section B row in the Seller-Paid column, Projected
Payments "Mortgage Insurance + $0"), labelled "Illustration with example figures. Not a real loan file." A fake
document made to pass as a real deal was not built; a redacted real one would still be stronger.

Open: his pick between the two versions, his wording, a real redacted CD.
