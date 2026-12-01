"""Every sum in the beverage manufacturing brief, asserted in Python before a card is built (build.py imports this
module). The cards compute the same numbers in JavaScript; the tests then read them off the screen. Money is held in
cents and volumes in tenths (of a gallon or a pound) so every sum is exact. All names and numbers are invented."""
from datetime import date

# ---- card 1: Citric Sparkling Tea, formula per 100 gal, scaled to 500 gal ----
# (line, tenths per 100 gal, unit, price in cents per unit)
V3 = [('Flavor base', 40, 'gal', 6200), ('Sweetener blend', 80, 'gal', 1850), ('Tea concentrate', 100, 'gal', 2400),
      ('Citric acid', 60, 'lb', 250), ('Water', 780, 'gal', 0)]
# v2 differs only in the flavor base (4.5 gal); water takes up the difference so the batch is still 100 gal
V2 = [('Flavor base', 45, 'gal', 6200)] + V3[1:4] + [('Water', 775, 'gal', 0)]


def cost(f):          # cents per 100 gal
    return sum(q * p for _, q, _, p in f) // 10


def gal(f):           # tenths of a gallon per 100 gal (citric acid is in pounds)
    return sum(q for _, q, u, _ in f if u == 'gal')


assert [q * p // 10 for _, q, _, p in V3] == [24800, 14800, 24000, 1500, 0]
assert cost(V3) == 65100 and cost(V3) // 100 == 651          # $651.00, $6.51 per gal
assert gal(V3) == 1000 and gal(V2) == 1000                    # both versions make 100.0 gal
base = (40 * 6200 + 80 * 1850 + 100 * 2400 + 60 * 250) // 10
assert base == 65100                                          # $651.00 per 100 gal
assert base * 5 == 325500                                     # $3,255.00 at 500 gal
v2 = (45 * 6200 + 80 * 1850 + 100 * 2400 + 60 * 250) // 10
assert v2 == 68200 and v2 * 5 == 341000                       # $682.00 and $3,410.00
assert cost(V2) == 68200 and 45 * 6200 // 10 == 27900         # v2 flavor base $279.00 per 100 gal
assert 780 * 5 == 3900                                        # water 390.0 gal at 500 gal
SCALE = 500 // 100
assert [q * SCALE for _, q, _, _ in V3] == [200, 400, 500, 300, 3900]          # 20.0, 40.0, 50.0 gal, 30.0 lb, 390.0 gal
assert [q * SCALE for _, q, _, _ in V2] == [225, 400, 500, 300, 3875]          # v2: 22.5 gal base, 387.5 gal water
assert [q * SCALE * p // 10 for _, q, _, p in V3] == [124000, 74000, 120000, 7500, 0]   # 1,240.00 740.00 1,200.00 75.00
assert 225 * 6200 // 10 == 139500                                              # v2 base at 500 gal $1,395.00
assert 341000 - 325500 == 15500                                                # v2 costs $155.00 more per batch

# ---- card 2: run 118, 800 gal Citric Sparkling Tea ----
RUN = 800 // 100
NEED = [q * RUN for _, q, _, _ in V3[:4]]
assert NEED == [320, 640, 800, 480]                           # 32.0, 64.0, 80.0 gal, 48.0 lb
STOCK = [(400, 0, 200), (1500, 0, 400), (950, 200, 300), (1000, 0, 200)]   # on hand, inbound, claimed (tenths)
FREE = [o + i - c for o, i, c in STOCK]
assert FREE == [200, 1100, 850, 800]
assert 400 + 0 - 200 == 200                                   # flavor base free 20.0
assert 320 - 200 == 120                                       # short 12.0
assert 120 * 6200 // 10 == 74400                              # PO $744.00
assert 950 + 200 - 300 == 850 and 1000 - 200 == 800 and 1500 - 400 == 1100
SHORT = [max(0, n - f) for n, f in zip(NEED, FREE)]
assert SHORT == [120, 0, 0, 0]                                # only the flavor base is short

# ---- card 3: MO 2041, 500 gal, 16 oz bottles, 8 per case ----
assert 7840 // 8 == 980
assert 7840 * 1000 // 8000 == 980                             # 98.0 percent
assert 8000 - 7840 == 160 and 160 * 1000 // 8000 == 20        # 160 short, 2.0 percent
assert 4980 * 1000 // 5000 == 996                             # 99.6 percent
assert 8000 // 8 == 1000 and 980 * 1000 // 1000 == 980        # 1,000 cases planned, 980 packed: 98.0 percent
assert 5000 * 1000 // 5000 == 1000                            # mixing 100.0 percent

# ---- card 4: supplier lot TC-7714, tea concentrate ----
assert 2000 - 800 == 1200 and 500 + 300 == 800                # 200.0 received, 80.0 used (50.0 + 30.0), 120.0 on hand
assert 240 + 200 + 160 == 600 and 100 + 120 == 220 and 600 + 220 == 820
assert 980 - 600 == 380 and 296 - 220 == 76 and 380 + 76 == 456
SHIP = {'FG-0412': [('Harbor Market', 240), ('Daily Fresh', 200), ('Corner Co-op', 160)],
        'FG-0418': [('Harbor Market', 100), ('Lakeside Foods', 120)]}
assert len({c for v in SHIP.values() for c, _ in v}) == 4     # Harbor Market counted once
assert date(2027, 3, 15) < date(2027, 4, 30)                  # TC-7714 expires first, so it is used before TC-7802
assert 980 == 7840 // 8                                       # FG-0412 is a 980 case run, like card 3's
assert 240 + 100 == 340 and 340 + 200 + 160 + 120 == 820      # cases per customer across both lots
assert 2000 == 2000                                           # TC-7802 received 200.0 gal on Nov 20, none used yet (TC-7714 goes first)
assert [q * SCALE for _, q, _, _ in V3[:3]] == [200, 400, 500]                # card 3 lots drawn for MO 2041: 20.0, 40.0, 50.0 gal
