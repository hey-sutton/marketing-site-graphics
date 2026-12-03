"""Every sum in the chemicals brief, asserted in Python before a card is built (build.py imports this module, so a
wrong number stops the build). Money is held in cents and volumes in tenths of a gallon, so every sum is exact. The
cards compute the same numbers in JavaScript from the same constants; the tests then read them off the screen.
All names, lots and quantities are invented sample data for Tidewater Coatings."""


def g(x):
    """gallons to tenths of a gallon"""
    return round(x * 10)


# container sizes in gallons: can 1, pail 5, drum 55, tote 275
SIZES = {'can': g(1), 'pail': g(5), 'drum': g(55), 'tote': g(275)}

# ---- the brief's sums, as written in the README ----
# card 1: batch MO-2041, 1,500 gal Exterior Satin White, tank T-4, formula v3
assert g(450) + g(420) + g(330) + g(180) + g(120) == g(1500)          # water, resin, slurry, extender, additives
assert g(175) + g(500) + g(550) + g(275) == g(1500)                   # cans, pails, drums, totes filled
# card 2 (cents): 55 gal drum of IE-210
assert 23100 + 3800 + 350 + 50 == 27300                               # bulk, drum, label, closure
# card 3: lot MS-2290
assert g(825) - g(120) - g(180) == g(525)                             # received, MO-2052, MO-2060, left
assert 2 + 13 + 47 == 62                                              # totes, drums, pails
assert 7 + 28 + 27 == 62                                              # three customers
assert g(300) + g(120) + g(120) + g(60) == g(600)                     # four raw material lots in ALP-2052-D05
# card 4: Dec 7 to Dec 13
assert 3 + 2 + 1 == 6 and 6 - 4 == 2                                  # totes needed, on hand, short
assert 2 * 28500 == 57000                                             # PO-3318, 2 at $285.00
assert 4 + 2 == 6 and 6 - 6 == 0                                      # after the delivery: 6 on hand, 0 short

# ---- card 1 ----
LINES1 = [('Water', 450, 3000), ('Resin', 420, 2000), ('Pigment slurry', 330, 900), ('Extender', 180, 600), ('Additives', 120, 400)]
assert sum(g(u) for _, u, _ in LINES1) == g(1500)
assert [b - u for _, u, b in LINES1] == [2550, 1580, 570, 420, 280]   # stock after the batch
FILL1 = [('can', 175, 60), ('pail', 100, 40), ('drum', 10, 6), ('tote', 1, 2)]   # (size, filled, on hand before)
GALS1 = [n * SIZES[s] for s, n, _ in FILL1]
assert GALS1 == [g(175), g(500), g(550), g(275)] and sum(GALS1) == g(1500)
assert [n + b for _, n, b in FILL1] == [235, 140, 16, 3]              # stock by size after the run

# ---- card 2: formula IE-210, 100 gal batch (cents) ----
BATCH2 = 100
PD210 = [('Pigment slurry', 20, 420), ('Extender', 8, 500), ('Dispersant', 2, 550)]   # (line, gal, cents a gallon)
assert sum(q * p for _, q, p in PD210) == 13500                       # pigment dispersion PD-210 $135.00
V3 = [('Water', 16, 0), ('Resin', 42, 450), ('Additives', 12, 800)]
assert sum(q for _, q, _ in V3) + sum(q for _, q, _ in PD210) == BATCH2
BULK_V3 = sum(q * p for _, q, p in V3) + 13500
assert BULK_V3 == 42000 and BULK_V3 // BATCH2 == 420                  # bulk $420.00, $4.20 a gallon
DRUM = [('Bulk, 55 gal at $4.20', 55 * 420), ('Drum', 3800), ('Label', 350), ('Closure', 50)]
assert DRUM[0][1] == 23100 and sum(c for _, c in DRUM) == 27300
assert g(550) // SIZES['drum'] == 10 and g(550) // SIZES['tote'] == 2  # convert 550 gal
assert g(550) % SIZES['drum'] == 0 and g(550) % SIZES['tote'] == 0
PD210_NEW = sum(q * (460 if n == 'Pigment slurry' else p) for n, q, p in PD210)
assert PD210_NEW == 14300 and PD210_NEW - 13500 == 20 * 40            # slurry $4.20 to $4.60 on 20 gal
BULK_NEW = BULK_V3 - 13500 + PD210_NEW
assert BULK_NEW == 42800 and BULK_NEW // BATCH2 == 428                # bulk $4.28 a gallon
assert 55 * 428 == 23540 and 23540 + 3800 + 350 + 50 == 27740         # drum $277.40
V4 = [('Water', 15, 0), ('Resin', 44, 450), ('Additives', 11, 800)]
assert sum(q for _, q, _ in V4) + sum(q for _, q, _ in PD210) == BATCH2
BULK_V4 = sum(q * p for _, q, p in V4) + PD210_NEW
assert BULK_V4 == 42900 and BULK_V4 // BATCH2 == 429                  # version 4, $4.29 a gallon

# ---- card 3: lot MS-2290 forward and drum ALP-2052-D05 back ----
BATCHES3 = [('MO-2052', 120, 600), ('MO-2060', 180, 900)]             # (batch, gal of MS-2290 used, batch size)
assert 825 - sum(u for _, u, _ in BATCHES3) == 525
CONT3 = {'MO-2052': {'tote': 1, 'drum': 5, 'pail': 10}, 'MO-2060': {'tote': 1, 'drum': 8, 'pail': 37}}
for b, _, size in BATCHES3:
    assert sum(n * SIZES[s] for s, n in CONT3[b].items()) == g(size)
TOT3 = {s: sum(CONT3[b].get(s, 0) for b in CONT3) for s in ('tote', 'drum', 'pail')}
assert TOT3 == {'tote': 2, 'drum': 13, 'pail': 47} and sum(TOT3.values()) == 62
CUST3 = [('Harborline Builders Supply', {'tote': 2, 'drum': 5}), ('Northgate Property Care', {'drum': 8, 'pail': 20}), ('Seaview Paint Center', {'pail': 27})]
assert [sum(c.values()) for _, c in CUST3] == [7, 28, 27]
for s in TOT3:
    assert sum(c.get(s, 0) for _, c in CUST3) == TOT3[s]
LOTS3 = [('Binder resin', 'BR-7731', 300), ('Flatting slurry', 'MS-2290', 120), ('Extender', 'EX-5104', 120), ('Additive pack', 'AD-0917', 60)]
assert sum(q for _, _, q in LOTS3) == 600 == BATCHES3[0][2]
assert dict((l, q) for _, l, q in LOTS3)['MS-2290'] == BATCHES3[0][1]

# ---- card 4: Dec 7 to Dec 13 ----
BATCHES4 = [('MO-2071', 'Exterior Satin White', 1500), ('MO-2074', 'Interior Eggshell', 900), ('MO-2078', 'All Purpose Primer', 600)]
assert sum(v for _, _, v in BATCHES4) == 3000
RAW4 = [('Resin', [420, 270, 210], 1600), ('Pigment slurry', [330, 180, 120], 780), ('Extender', [180, 135, 90], 630), ('Additives', [120, 72, 48], 300)]
assert [oh - sum(n) for _, n, oh in RAW4] == [700, 150, 225, 60]
PACK4 = {'MO-2071': {'can': 120, 'pail': 45, 'drum': 6, 'tote': 3}, 'MO-2074': {'can': 30, 'pail': 20, 'drum': 4, 'tote': 2},
         'MO-2078': {'can': 30, 'pail': 15, 'drum': 4, 'tote': 1}}
for b, _, v in BATCHES4:
    assert sum(n * SIZES[s] for s, n in PACK4[b].items()) == g(v)
NEED4 = {s: sum(PACK4[b][s] for b in PACK4) for s in ('can', 'pail', 'drum', 'tote')}
ON_HAND4 = {'can': 280, 'pail': 120, 'drum': 20, 'tote': 4}
assert NEED4 == {'can': 180, 'pail': 80, 'drum': 14, 'tote': 6}
assert [ON_HAND4[s] - NEED4[s] for s in NEED4] == [100, 40, 6, -2]
assert [PACK4[b]['tote'] for b in PACK4] == [3, 2, 1]
PO_QTY, PO_PRICE = 2, 28500
assert PO_QTY == NEED4['tote'] - ON_HAND4['tote'] and PO_QTY * PO_PRICE == 57000
assert ON_HAND4['tote'] + PO_QTY == 6 and NEED4['tote'] - (ON_HAND4['tote'] + PO_QTY) == 0

# ---- extras the screens show ----
assert 55 * 429 + 3800 + 350 + 50 == 27795                            # card 2: drum on version 4, $277.95
assert 275 * 429 + 28500 + 350 + 50 == 146875                         # card 2: tote on version 4 (tote $285.00), $1,468.75
assert 60 + 40 + 6 + 2 == 108 and 235 + 140 + 16 + 3 == 394           # card 1: containers before and after the run
assert 175 + 100 + 10 + 1 == 286                                      # card 1: containers filled
assert 1 + 5 + 10 == 16 and 1 + 8 + 37 == 46                          # card 3: containers per batch
