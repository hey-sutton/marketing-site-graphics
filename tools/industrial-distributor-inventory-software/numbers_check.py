"""Every number the industrial supply distributor cards show, asserted in Python before a card is built (build.py and the
tests import this module). The cards compute the same numbers in JavaScript from the same data; the tests then read
them back off the screen. All names, items and quantities are invented sample data for Halvern Industrial Supply."""
from decimal import Decimal as D

# ---- card 1: customer part number to the stocked item (alias items), SO-20614 for Ridgeway Packaging ----
# lines already on the order: SKU, qty, unit, price, bin
LINES = [('HC-12SS', 100, 'ea', D('0.84'), 'B-04'), ('VB-A48', 6, 'ea', D('14.20'), 'D-21'), ('GR-EP2', 24, 'ea', D('6.35'), 'C-07')]
AMTS = [q * p for _, q, _, p, _ in LINES]
assert AMTS == [D('84.00'), D('85.20'), D('152.40')]
assert sum(AMTS) == D('321.60')                       # 84.00 + 85.20 + 152.40
UNITS_BEFORE = sum(x[1] for x in LINES)
assert UNITS_BEFORE == 130                            # 100 + 6 + 24
# the line the customer sent by their own part number: alias RPC-88140 fulfills from stocked item BRG-6204
ALIAS, ITEM = 'RPC-88140', 'BRG-6204'
NEW_QTY, NEW_PRICE = 40, D('8.65')
assert NEW_QTY * NEW_PRICE == D('346.00')
TOTAL = sum(AMTS) + NEW_QTY * NEW_PRICE
assert TOTAL == D('667.60')                           # 321.60 + 346.00
UNITS = UNITS_BEFORE + NEW_QTY
assert UNITS == 170 and len(LINES) + 1 == 4           # 130 + 40, 4 lines
# BRG-6204 stock by bin
BINS = [('A-12', 96), ('A-13', 52), ('C-02', 12)]
ON_HAND = sum(b[1] for b in BINS)
assert ON_HAND == 160                                 # 96 + 52 + 12
COMMITTED_BEFORE = [('SO-20588', 24)]
AVAIL_BEFORE = ON_HAND - sum(c[1] for c in COMMITTED_BEFORE)
assert AVAIL_BEFORE == 136                            # 160 - 24, shown on the new line
COMMITTED = COMMITTED_BEFORE + [('SO-20614', NEW_QTY)]
assert sum(c[1] for c in COMMITTED) == 64             # 24 + 40
AVAIL = ON_HAND - 64
assert AVAIL == 96                                    # 160 - 64
assert AVAIL_BEFORE >= NEW_QTY and BINS[0][1] >= NEW_QTY   # in stock, and the first bin covers the pick
# aliases of BRG-6204: each one maps to exactly this one stocked item and holds no stock of its own
ALIASES = [('RPC-88140', 'Ridgeway Packaging'), ('MPL-3310', 'Millbrook Plastics'), ('KV-204SS', 'Interchange number')]
assert len(ALIASES) == 3 and ALIASES[0][0] == ALIAS
# the pick: 4 lines, every unit on the order
PICK = [x[1] for x in LINES] + [NEW_QTY]
assert len(PICK) == 4 and sum(PICK) == UNITS == 170   # 100 + 6 + 24 + 40

# ---- card 2: assemble to order, hose assembly HA-08-36 for SO-20631 (Tallgrass Feed Mill) ----
SO2 = [('HA-08-36', 12, D('46.50')), ('QC-08', 6, D('18.40'))]
assert [q * p for _, q, p in SO2] == [D('558.00'), D('110.40')]
assert sum(q * p for _, q, p in SO2) == D('668.40')   # 558.00 + 110.40
assert sum(q for _, q, _ in SO2) == 18                # 12 + 6
MAKE = SO2[0][1]
assert MAKE == 12
# BOM v2 per assembly: SKU, qty per, unit, cost, on hand before
BOM = [('HSE-08', 3, 'ft', D('4.10'), 250), ('FT-08J', 2, 'ea', D('3.85'), 180), ('FR-08', 2, 'ea', D('1.15'), 64)]
PER = [q * c for _, q, _, c, _ in BOM]
assert PER == [D('12.30'), D('7.70'), D('2.30')]
ROLLED = sum(PER)
assert ROLLED == D('22.30')                           # 12.30 + 7.70 + 2.30
assert PER[1] + PER[2] == D('10.00')                  # phone: fitting and ferrule on one row, 7.70 + 2.30
NEED = [q * MAKE for _, q, _, _, _ in BOM]
assert NEED == [36, 24, 24]                           # 3 x 12, 2 x 12, 2 x 12
MAT = [n * b[3] for n, b in zip(NEED, BOM)]
assert MAT == [D('147.60'), D('92.40'), D('27.60')]
assert sum(MAT) == D('267.60') == ROLLED * MAKE       # 147.60 + 92.40 + 27.60 = 12 x 22.30
# hose reels are lots, picked oldest first
REELS = [('RL-2207', 'Oct 14', 22), ('RL-2241', 'Nov 3', 228)]
assert sum(r[2] for r in REELS) == BOM[0][4] == 250   # 22 + 228
TAKE = [min(REELS[0][2], NEED[0]), NEED[0] - min(REELS[0][2], NEED[0])]
assert TAKE == [22, 14] and sum(TAKE) == 36           # all of the oldest reel first, then 14 ft
AFTER = [b[4] - n for n, b in zip(NEED, BOM)]
assert AFTER == [214, 156, 40]                        # 250 - 36, 180 - 24, 64 - 24
assert REELS[1][2] - TAKE[1] == 214                   # 228 - 14
assert [t * BOM[0][3] for t in TAKE] == [D('90.20'), D('57.40')] and sum(t * BOM[0][3] for t in TAKE) == MAT[0]  # 90.20 + 57.40 = 147.60
assert all(b[4] >= n for n, b in zip(NEED, BOM))      # every component In Stock
LABEL, LABEL_BIN = 'LB-60412', 'S-04'

# ---- card 3: a sales order from the customer's PO document (Millbrook Plastics, PO 77120) ----
# lines read from the document: text as read, matched SKU (None = Missing), qty, price
DOC = [('BRG-6204 BEARING 6204 2RS', 'BRG-6204', 30, D('8.65')), ('VB-B62', 'VB-B62', 4, D('19.80')),
       ('HC-16SS', 'HC-16SS', 50, D('0.96')), ('PTFE TAPE 1/2 IN', None, 36, D('1.45'))]
assert DOC[0][0].startswith(DOC[0][1]) and DOC[0][1] == ITEM      # read by your SKU (no alias matching shown)
DAMT = [q * p for _, _, q, p in DOC]
assert DAMT == [D('259.50'), D('79.20'), D('48.00'), D('52.20')]
READY = [a for a, d in zip(DAMT, DOC) if d[1]]
assert len(READY) == 3 and sum(READY) == D('386.70')  # 259.50 + 79.20 + 48.00, before the Missing line is fixed
assert sum(DAMT) == D('438.90')                       # + 52.20 once TP-12 is chosen
assert sum(d[2] for d in DOC) == 120                  # 30 + 4 + 50 + 36
assert sum(1 for d in DOC if not d[1]) == 1
TAPES = [('TP-12', 140), ('TP-34', 62), ('TP-12Y', 18)]
assert TAPES[0][1] >= DOC[3][2]                       # TP-12 covers 36

# ---- card 4: reserve stock for a contractor's job order (SO-20655, Northfork Mechanical) ----
SO4 = [('PB-208', 24, D('38.40')), ('SP-4016', 8, D('21.75'))]
assert [q * p for _, q, p in SO4] == [D('921.60'), D('174.00')]
assert sum(q * p for _, q, p in SO4) == D('1095.60')  # 921.60 + 174.00
assert sum(q for _, q, _ in SO4) == 32                # 24 + 8
PB_LABELS = [('LB-51102', 'A-21', 24), ('LB-51187', 'A-21', 16), ('LB-51240', 'A-22', 20)]
PB_ON_HAND = sum(l[2] for l in PB_LABELS)
assert PB_ON_HAND == 60                               # 24 + 16 + 20
RESERVED = PB_LABELS[0][2]
assert RESERVED == SO4[0][1] == 24                    # one full label covers the line
assert PB_ON_HAND - RESERVED == 36 == 16 + 20         # available to other orders after the reserve
