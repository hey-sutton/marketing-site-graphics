# Chemicals graphics: generator and tests

Source for `graphics/chemicals/card-1.js` to `card-4.js`, page /industries (Chemicals item `6a9ae49875191a02c4625709`), Graphic Key `chemicals`. The manifest lists `"chemicals": [1, 2, 3, 4]` and the version is bumped to 1.57.0. The release tag, the loader's `BASE` and the CMS Graphic Key are left to the release owner. Demos loaded: 4 of 4.

* **Frame:** the shared Watch and Try it frame (`tools/electronics/frame.py`) with the app shell and the phone layout, built the way `tools/medical-devices` is built (read only prefilled field, no typing, no step arrows, no status pill, no module nav, 10 px photo strip and a short detail list on phones, `prune()` per card). `build.py` sets the key, the label, the sample company (Tidewater Coatings, all names and numbers invented) and the Studio popover's "Get help: From the Sutton team".
* **Shared code:** `common.py` holds the CSS and helpers all four cards use (tiles, record tables, key value lines, action bars, segmented control).
* **Build:** `python3 tools/chemicals/build.py` rebuilds all four, or pass card numbers. It first imports `numbers_check.py`, which asserts every sum on screen.
* **Card 1: Tank Batches & Packaging Runs.** Start: batch orders, field prefilled `MO-2041`. Open order (1,500 gal Exterior Satin White, tank T-4, formula v3), Complete batch (water 450, resin 420, slurry 330, extender 180, additives 120 = 1,500 gal deducted, stock 2,550, 1,580, 570, 420, 280, lot ESW-1202A assigned), open the lot, Fill into containers (175 + 500 + 550 + 275 = 1,500 gal), Stock by size (235 cans, 140 pails, 16 drums, 3 totes).
* **Card 2: Formulas, Packaging & Units.** Start: formulas, field prefilled `IE-210`. Open formula (levels, pigment dispersion PD-210 $135.00, bulk $420.00, $4.20 a gallon), open the 55 gal drum (231.00 + 38.00 + 3.50 + 0.50 = $273.00), Convert 550 gal (10 drums, 2 totes), raise the slurry to $4.60 (bulk $4.28, drum $277.40), Save as version 4 (resin 44, additives 11 gal, $4.29).
* **Card 3: Lot Tracing to the Container.** Start: lot search, field prefilled `MS-2290`. Search (825 gal), Show batches (MO-2052 120 gal, MO-2060 180 gal, 525 left), List containers (2 totes, 13 drums, 47 pails, 62), Show customers (7 + 28 + 27 = 62), Trace drum ALP-2052-D05 (four raw material lots, 300 + 120 + 120 + 60 = 600 gal).
* **Card 4: Purchasing & Container Stock.** Start: planning, field prefilled `Dec 7 to Dec 13`. Open week (three batches, 3,000 gal, raw balances +700, +150, +225, +60), Containers (+100, +40, +6, -2 totes), open the tote shortage (3 + 2 + 1 = 6 needed, 4 on hand, 2 short), Raise purchase order (PO-3318, 2 at $285.00 = $570.00), Receive delivery (2 of 2, 6 on hand, 0 short).
* **Tests:** `test_card1.py` to `test_card4.py` run the shared harness through `chem_tests.py`: Watch and Try it, every caption and number, empty start screens, read only prefilled fields (no typing), timing, Replay, Studio popover, reduced motion, edges at four widths, a navigation walk at 1300, 768, 480, 390 and 340 px, and the phone rules. The text scan bans dashes as punctuation, "Digit", "recipe", plan and tier wording, market size words, concept or illustrative tags, compliance wording (SDS, GHS, REACH, TSCA, DOT, hazmat), density or temperature wording, tank sensor or returnable container wording, and real chemical, paint or supplier names. All four finish with 0 failures; `tools/check_click_only.py chemicals` passes; `tools/test_graphics.py` mounts all four through the real loader.
* `shots.py N [card widths]` steps one card through Try it and saves a screenshot per step (default folder `/tmp/chemicals_shots`).

Run with `pip install playwright pillow`. Set `PW_CHROME` to a Chromium binary already on the machine.

Backgrounds are copies of `graphics/brewery/bg-1.jpg` to `bg-4.jpg`, one per card.

## Where the Sutton claims in the demos come from
* Batch orders with separate packaging orders, backflush, automatic lot numbers: introduced for a chemical customer in 2026, per the brief.
* Packaging in BOMs, unit conversions (fixed ratios per item): confirmed across accounts.
* Raw material lots through to filled containers: lot traceability confirmed.
* Purchase orders, receiving: confirmed. Planning view and shortage alerts: per the page copy review file.
* Formula versions, formula levels and intermediates: as written in the approved page copy; confirm with the product team before release.

## Held back (not shown in any demo)
Hazmat and DOT shipping, SDS or GHS labels, REACH or TSCA reporting, tank level monitoring or sensors, returnable container tracking, density or temperature based conversions.

## Left for the release owner and Han
1. Merge, tag `v1.57.0` on the merged main commit, point the loader's `BASE` at it, set `graphic-key` to `chemicals` on the CMS item (leave it draft).
2. The page copy in `Chemicals_copy.md` is still only a proposal: nothing has been written to the CMS and nothing is published.
3. Not touched: hero and solution images, usp fallback images, testimonial, related industries, related feature cards, related comparisons, slug and name.
4. Industry picker: only needed if Chemicals is a new page (the copy file says the live item exists). Confirm it is already on the home, industry and compare pickers.
