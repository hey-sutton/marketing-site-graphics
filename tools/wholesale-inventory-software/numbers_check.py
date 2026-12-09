"""Every number the four wholesale distributor cards show, asserted in Python before a card is built (build.py and the
tests import this module). The cards compute the same numbers in JavaScript from the same data; the tests then read
them back off the screen. All names, items and quantities are invented sample data for Marlow Creek Supply."""
from decimal import Decimal as D

# ---- card 1: ship what you have, buy the rest (SO-10482) ----
# lines in the order they sit on the order: SKU, ordered, on hand, unit, price. MB-26 is first: Convert to purchase order takes the
# vendor from the first line that has a preferred vendor, so the mop buckets decide the vendor (Tallis Works Janitorial)
SO = [('MB-26', 6, 0, 'ea', D('79.00')), ('DS-24L', 40, 40, 'cs', D('21.60')), ('PT-6R', 25, 25, 'cs', D('27.75'))]
assert len(SO) == 3
UNITS = sum(x[1] for x in SO)
assert UNITS == 71                                    # 6 + 40 + 25
AMTS = [x[1] * x[4] for x in SO]
assert AMTS == [D('474.00'), D('864.00'), D('693.75')]
assert sum(AMTS) == D('2031.75')                      # 474.00 + 864.00 + 693.75
SHIP = [min(x[1], x[2]) for x in SO]                  # what is on hand ships: the mop buckets have none
assert SHIP == [0, 40, 25] and sum(SHIP) == 65        # 40 + 25 = 65 cs in 2 packages (one as is container per picked line)
PKGS = sum(1 for q in SHIP if q)
assert PKGS == 2
LEFT = [x[1] - q for x, q in zip(SO, SHIP)]
assert LEFT == [6, 0, 0] and sum(LEFT) == 6           # 6 ea of MB-26 stay open on the same order
assert sum(SHIP) + sum(LEFT) == UNITS                 # 65 + 6 = 71
DS_AVAIL = SO[1][2]
assert DS_AVAIL == 40                                 # DS-24L on hand 80 in card 3, SO-10487 takes 40, which leaves these 40
PO_COST = D('48.50')
PO_QTY = SO[0][1]
assert PO_QTY == 6 and PO_QTY * PO_COST == D('291.00')  # PO-2296: 6 ea at the vendor price, nothing else on it
PO_TOTAL = PO_QTY * PO_COST
# orders list, Not Shipped tab: units per order (SO-10487 and SO-10476 appear in card 3)
ORDERS = {'SO-10476': 42, 'SO-10479': 64, 'SO-10482': UNITS, 'SO-10485': 30, 'SO-10487': 289, 'SO-10491': 36}

# ---- card 2: retail and wholesale stock pushed to the store (Inventory, Items, Retail store location) ----
# available = in stock - quarantined - committed, rounded and floored at 0 (the push); the Available column shows the unfloored number
# rows: SKU, in stock, quarantined, committed
STK = [('HP-8', 150, 10, 20), ('SB-32', 80, 0, 24), ('MF-12', 36, 6, 40)]
AVAIL = [i - q - c for _, i, q, c in STK]
assert AVAIL == [120, 56, -10]                        # 150 - 10 - 20, 80 - 0 - 24, 36 - 6 - 40
PUSH = [max(0, a) for a in AVAIL]
assert PUSH == [120, 56, 0]                           # MF-12 floors at 0, a negative number is never pushed
NEW_ORDER = ('SO-10531', 30)                          # a wholesale order for HP-8 that ships from the Retail store location
COMMIT2 = STK[0][3] + NEW_ORDER[1]
assert COMMIT2 == 50                                  # 20 + 30
AVAIL2 = STK[0][1] - STK[0][2] - COMMIT2
assert AVAIL2 == 90 and AVAIL[0] - AVAIL2 == NEW_ORDER[1]   # 150 - 10 - 50 = 90, 30 less than the 120 before
PUSH2 = max(0, AVAIL2)
assert PUSH2 == 90
HP8_PRICE = D('36.00')
LINE_TOT = HP8_PRICE * NEW_ORDER[1]
assert LINE_TOT == D('1080.00')                       # 30 x 36.00

# ---- card 3: load check at the truck (SO-10487, shipment SHP-4412) ----
PICK_LINE = ('DS-24L', 40)
LABELS = [('LB-50288', 'Oct 28', 40), ('LB-50342', 'Nov 18', 40)]   # FIFO: oldest first
assert LABELS[0][2] >= PICK_LINE[1]                   # the oldest label covers the line
# DS-24L on hand 40 + 40 = 80; SO-10487 takes 40, which leaves the 40 that card 1 shows available for SO-10482
assert sum(l[2] for l in LABELS) - PICK_LINE[1] == DS_AVAIL == 40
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
