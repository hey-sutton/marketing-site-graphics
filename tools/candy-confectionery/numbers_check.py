"""Every sum in the candy and confectionery brief, asserted in Python before a card is built (build.py imports this
module). Weights are held in tenths of a kg and money in cents, so every sum is exact. The cards compute the same
numbers in JavaScript from the same constants; the tests then read them off the screen. All data is invented."""

# ---- the brief's asserts, as written ----
# card 1
assert 450*920//10 + 550*700//10 == 79900
assert 200*310//10 + 300*920//10 + 50*940//10 == 38500 and 38500*10//550 == 700
assert 3*79900 == 239700 and 1350 + 1650 == 3000
assert 2250*100//10 == 22500 and 239700 + 22500 == 262200 and 262200*10//3000 == 874
# card 2
assert 6000 - 1500 == 4500 and 4500*920//10 == 414000
assert 40000 + 30000 == 70000 and 5500 >= 5000
# card 3
assert 3000 + 1500 == 4500 and 10000 - 4500 == 5500
assert 400 + 340 == 740 and 1000 - 740 == 260 and 600 - 450 == 150
assert 740 + 450 == 1190 and 260 + 150 == 410
# card 4
assert 3920*100//4000 == 98 and 392000//200 == 1960
assert 1960//4 == 490 and 1600 + 1400 + 400 + 600 == 4000

# ---- card 1: layered BOMs (kg in tenths, cents per kg) ----
BASE = 1000                       # 100.0 kg of truffle mass
SHELL, GANACHE = 450, 550         # 45.0 kg shell chocolate, 55.0 kg ganache
CHOC, CREAM, FLAVOR = 920, 310, 940
GN = [('cream', 200, CREAM), ('chocolate', 300, CHOC), ('flavor', 50, FLAVOR)]   # per 55.0 kg of ganache
assert sum(q for _, q, _ in GN) == GANACHE and SHELL + GANACHE == BASE
GN_COST = sum(q * p // 10 for _, q, p in GN)
assert [q * p // 10 for _, q, p in GN] == [6200, 27600, 4700] and GN_COST == 38500
GN_PER_KG = GN_COST * 10 // GANACHE
assert GN_PER_KG == 700
BASE_COST = SHELL * CHOC // 10 + GANACHE * GN_PER_KG // 10
assert BASE_COST == 79900 and BASE_COST * 10 // BASE == 799
K = 3
assert BASE * K == 3000 and SHELL * K == 1350 and GANACHE * K == 1650
assert [q * K for _, q, _ in GN] == [600, 900, 150]
BATCH = K * BASE_COST
assert BATCH == 239700
assert 1350 * CHOC // 10 == 124200 and sum(q * K * p // 10 for _, q, p in GN) == 115500 and 124200 + 115500 == BATCH
CHOC2 = CHOC + 100
CHOC_KG = SHELL * K + 300 * K
assert CHOC_KG == 2250 and CHOC_KG * 100 // 10 == 22500
BATCH2 = BATCH + CHOC_KG * 100 // 10
assert BATCH2 == 262200 and BATCH2 * 10 // 3000 == 874
assert 1350 * CHOC2 // 10 == 137700 and (600 * CREAM + 900 * CHOC2 + 150 * FLAVOR) // 10 == 124500 and 137700 + 124500 == BATCH2

# ---- card 2: the Valentine's run check (kg in tenths, counts in units) ----
NEED, ON_HAND, COMMITTED, LATE_PO = 6000, 2500, 1000, 2000
FREE = ON_HAND - COMMITTED
assert FREE == 1500
SHORT = NEED - FREE                # the Jan 12 order lands after the Jan 8 run, so it does not count
assert SHORT == 4500 and SHORT * CHOC // 10 == 414000
assert FREE + SHORT == NEED
BOX_NEED, BOX_ON_HAND = 5000, 5500
assert BOX_ON_HAND >= BOX_NEED
WRAP_NEED, WRAP_ON_HAND, WRAP_IN = 60000, 40000, 30000
assert WRAP_ON_HAND + WRAP_IN == 70000 and 70000 >= WRAP_NEED

# ---- card 3: lot CHOC-D-4417 (kg in tenths) ----
RECEIVED = 10000
BATCHES = [('B-0211', 'Dark Truffle', 3000), ('B-0214', 'Mint Bark', 1500)]
USED = sum(b[2] for b in BATCHES)
assert USED == 4500 and RECEIVED - USED == 5500
PACKS = {'B-0211': (1000, [('Mercer Gifts', 400), ('Web store', 340)]), 'B-0214': (600, [('Harbor Candy Co', 450)])}
SHIPPED = {k: sum(c[1] for c in v[1]) for k, v in PACKS.items()}
assert SHIPPED == {'B-0211': 740, 'B-0214': 450}
assert PACKS['B-0211'][0] - 740 == 260 and PACKS['B-0214'][0] - 450 == 150
assert sum(SHIPPED.values()) == 1190 and 260 + 150 == 410

# ---- card 4: MO 3308 (kg in tenths) ----
TARGET, ACTUAL = 4000, 3920
assert ACTUAL * 100 // TARGET == 98 and ACTUAL * 1000 // TARGET == 980      # 98.0 percent
BAG_G = 200
BAGS = ACTUAL * 100 // BAG_G       # 392.0 kg is 392,000 g
assert BAGS == 1960 and TARGET * 100 // BAG_G == 2000
KITS = BAGS // 4
assert KITS == 490 and KITS * 4 == BAGS
DEDUCT = [('Sugar', 1600), ('Glucose syrup', 1400), ('Gelatin', 400), ('Flavor and color', 600)]
assert sum(d[1] for d in DEDUCT) == TARGET
