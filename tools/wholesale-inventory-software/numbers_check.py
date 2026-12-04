"""Every number the four wholesale distributor cards show, asserted in Python before a card is built (build.py and the
tests import this module). The cards compute the same numbers in JavaScript from the same data; the tests then read
them back off the screen. All names, items and quantities are invented sample data for Marlow Creek Supply."""
from decimal import Decimal as D

# ---- card 1: back orders and drop ships on one order (SO-10482) ----
# lines: SKU, ordered, available, unit, price
SO = [('DS-24L', 40, 40, 'cs', D('21.60')), ('TB-33', 30, 18, 'cs', D('38.40')),
      ('PT-6R', 25, 25, 'cs', D('27.75')), ('MB-26', 6, 0, 'ea', D('79.00'))]
assert len(SO) == 4
UNITS = sum(x[1] for x in SO)
assert UNITS == 101                                   # 40 + 30 + 25 + 6
AMTS = [x[1] * x[4] for x in SO]
assert AMTS == [D('864.00'), D('1152.00'), D('693.75'), D('474.00')]
assert sum(AMTS) == D('3183.75')
SHIP_NOW = [min(x[1], x[2]) for x in SO[:3]]
assert SHIP_NOW == [40, 18, 25] and sum(SHIP_NOW) == 83  # 40 + 18 + 25
BACK = SO[1][1] - SO[1][2]
assert BACK == 12                                     # 30 ordered, 18 available
DROP = SO[3][1]
DROP_COST = D('48.50')
assert DROP == 6 and DROP * DROP_COST == D('291.00')  # drop ship PO-2291: 6 ea at $48.50
assert sum(SHIP_NOW) + BACK + DROP == UNITS           # 83 + 12 + 6 = 101
# aged back order list, oldest first: SO, cases, days (BOL), and the SKUs in the same order. None of them appears in another card
BO_SKUS = ['MH-24', 'FW-12', 'LN-60', 'TB-33']
BOL = [('SO-10391', 20, 19), ('SO-10422', 8, 12), ('SO-10455', 15, 6), ('SO-10482', 12, 0)]
assert [b[2] for b in BOL] == sorted([b[2] for b in BOL], reverse=True)
assert sum(b[1] for b in BOL) == 55                   # 20 + 8 + 15 + 12
assert sum(1 for b in BOL if b[2] > 14) == 1
# before: 3 lines and 43 cases; the new 12 makes 4 lines and 55 cases; the drop ship line is not a back order
assert sum(b[1] for b in BOL[:3]) == 43 and 43 + BACK == 55
# orders list, Unfulfilled tab: units per order
ORDERS = {'SO-10476': 42, 'SO-10479': 64, 'SO-10482': UNITS, 'SO-10485': 30, 'SO-10487': 289}

# ---- card 2: keep QuickBooks, move operations ----
ITEMS_READY, ITEMS_REVIEW = 1281, 3
assert ITEMS_READY + ITEMS_REVIEW == 1284
IMPORT = [('Items', 1284), ('Customers', 316), ('Vendors', 42), ('Price lists', 7)]
assert sum(x[1] for x in IMPORT) == 1649
assert len(IMPORT) == 4 and 1649 - ITEMS_REVIEW == 1646
# first order on the imported price list "Clinics B": SKU, cases, price
INV = [('GL-NM', 12, D('64.80')), ('HS-8', 10, D('42.00')), ('PT-6R', 8, D('26.40'))]
assert [q * p for _, q, p in INV] == [D('777.60'), D('420.00'), D('211.20')]
assert sum(q * p for _, q, p in INV) == D('1408.80')
assert sum(q for _, q, _ in INV) == 30

# ---- card 3: load check at the truck (SO-10487, shipment SHP-4412) ----
PICK_LINE = ('DS-24L', 40)
LABELS = [('LB-50288', 'Oct 28', 40), ('LB-50342', 'Nov 18', 40)]   # FIFO: oldest first
assert LABELS[0][2] >= PICK_LINE[1]                   # the oldest label covers the line
# DS-24L on hand 40 + 40 = 80; SO-10487 takes 40, which leaves the 40 that card 1 shows available for SO-10482
assert sum(l[2] for l in LABELS) - PICK_LINE[1] == SO[0][2] == 40
PALLETS = [('PLT-30411', 40), ('PLT-30412', 48), ('PLT-30413', 60), ('PLT-30414', 60), ('PLT-30415', 45), ('PLT-30416', 36)]
assert len(PALLETS) == 6
CASES = sum(p[1] for p in PALLETS)
assert CASES == 289                                   # 40 + 48 + 60 + 60 + 45 + 36
assert 20 + 16 == 36                                  # PLT-30416 is mixed: 20 cs gloves and 16 cs hand soap
SCANNED = len(PALLETS) + 1                            # PLT-30398 from SO-10476 was staged at the same door
XP_CASES = 30 + 12                                    # PLT-30398: CU-16 30 cs, NP-8 12 cs
assert XP_CASES == 42 == ORDERS['SO-10476']           # the whole of SO-10476 (pick up, card 1) is on that pallet
assert SCANNED == 7 and SCANNED - 1 == 6
assert ORDERS['SO-10487'] == CASES

# ---- card 4: rep commissions by product line (Studio build) ----
LINES = [('Janitorial', D('18450.00'), D('0.06')), ('Paper', D('12300.00'), D('0.04')),
         ('Food service', D('8640.00'), D('0.05')), ('Gloves and safety', D('5200.00'), D('0.07'))]
COMM = [s * r for _, s, r in LINES]
assert COMM == [D('1107.00'), D('492.00'), D('432.00'), D('364.00')]
SALES = sum(s for _, s, _ in LINES)
EARNED = sum(COMM)
assert SALES == D('44590.00') and EARNED == D('2395.00')
JAN = [('SO-10432', D('6200.00')), ('SO-10447', D('4850.00')), ('SO-10461', D('3900.00')), ('SO-10418', D('3500.00'))]
assert sum(x[1] for x in JAN) == LINES[0][1]
assert [x[1] * D('0.06') for x in JAN] == [D('372.00'), D('291.00'), D('234.00'), D('210.00')]
assert sum(x[1] * D('0.06') for x in JAN) == COMM[0]
OPEN, PAID = D('640.00'), D('640.00')
BAL = OPEN - PAID + EARNED
assert BAL == D('2395.00')
ADJ = -(JAN[2][1] * D('0.06') / 2)                    # split credit on SO-10461, half to the second rep
assert ADJ == D('-117.00') and BAL + ADJ == D('2278.00')
