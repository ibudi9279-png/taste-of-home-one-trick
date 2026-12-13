# Build log — Taste of Home: One Line, One Trick

Competition: u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4
Gate: /output/entry.txt, UTF-8, 1–200 characters, not only whitespace.
Judge order: named dish + one trick, mouth-watering first, humour growing
out of the cooking, specific/doable trick, natural table voice.

## Candidates drafted (10) and why most were cut

1. Mum's klepon, still steaming, frozen gula melaka cube — KEPT (see below).
2. Dad's martabak manis, 1-hour rest, sugar on bubbles, 40g butter — strong,
   but "quality control" first-slice gag is a field cliché (cook's tax).
3. Mum's pisang goreng, ice batter, double-fry 170°C — sensory, but the
   burnt-tongue closer is generic.
4. Grandma's bakso, 500g beef + 100g ice, 80°C water — specific, less
   mouth-watering on the page; counting-bowl joke is stock.
5. Mum's sate ayam, charcoal fan, kecap char — smoky and good, but sate
   lines are common and the closer is a slogan shape.
6. Dad's nasi uduk, knotted pandan, lid shut 10 minutes — fragrant but
   quiet; no physical payoff beat.
7. Mum's bubur ayam, silky collapse, fake cough — the cough gag is borrowed
   field humour.
8. Grandma's perkedel, fry-don't-boil potatoes, 40g patties — doable trick,
   weaker steam/burst imagery.
9. Klepon variant ending "wear dessert" — same dish, flatter closer.
10. Dad's sop buntut, charred shallots, 2-hour simmer — rich, but again the
    "check it's tender" biggest-piece gag.

Obvious first ideas (grandma/mum/dad + fried rice, rendang, chicken soup,
cook's tax / crispy bits) were discarded up front: the field clusters there.

## Why klepon won

- Mouth-watering first: steaming, pandan, salted coconut, chewy, molten —
  a burst you can feel, not just a flavour claim.
- One specific, doable trick with layered numbers: frozen 5g gula melaka
  cube sealed inside 12g pandan dough, checkpoint "30 seconds past
  floating" (freezing stops leaks while the centre melts).
- Humour as consequence: "eat the first over the sink or wear it" grows
  directly out of the molten burst; personal stake, short punchy closer.
- Uses 199 of 200 characters for the consequence beat instead of stopping
  short.

## Tests

- Two runs to separate temp dirs, byte-identical, 199 chars, single line,
  no trailing newline.
- Negative test: guard exits 1 on blank / >200 chars / multi-line input.
- One genuine revision after first test (see git history / session):
  guard hardened and line trimmed from exactly 200 to 199 characters.
