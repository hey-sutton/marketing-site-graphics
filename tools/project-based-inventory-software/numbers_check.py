"""Every number the four field service cards show, asserted in Python before a card is built (build.py and the tests
import this module). The cards compute the same numbers in JavaScript from the same data; the tests then read them back
off the screen. All names, items and quantities are invented sample data for Tamsen Valley Heating and Plumbing.
Every truck is its own location (an address with one bin), named Truck 2, Truck 4 and Truck 6, next to Main shop."""
from decimal import Decimal as D

# ---- card 1: restock Truck 4 from Main shop (transfer order TO-0412, Auto-receive) ----
# lines in the order they are scanned: SKU, source bin, qty to pick, unit, available at Main shop, Truck 4 on hand before
TO = [('CAP-455', 'A-07', 6, 'ea', 38, 1), ('CON-30A', 'A-12', 4, 'ea', 22, 0), ('IGN-HS2', 'B-03', 3, 'ea', 15, 1),
      ('FLT-1625', 'C-09', 12, 'ea', 140, 4), ('CU-38', 'D-04', 50, 'ft', 600, 25)]
assert len(TO) == 5                                           # 5 items scanned, 5 lines on the order, 5 lines picked
EA = sum(t[2] for t in TO if t[3] == 'ea')
FT = sum(t[2] for t in TO if t[3] == 'ft')
assert EA == 25 and FT == 50                                  # 6 + 4 + 3 + 12 = 25 ea, plus 50 ft of copper (never added to the ea)
assert all(t[2] <= t[4] for t in TO)                          # never pick more than is available
SHOP_AFTER = [t[4] - t[2] for t in TO]
TRUCK_AFTER = [t[5] + t[2] for t in TO]
assert SHOP_AFTER == [32, 18, 12, 128, 550]                   # 38 - 6, 22 - 4, 15 - 3, 140 - 12, 600 - 50 (not shown, kept for the test)
assert TRUCK_AFTER == [7, 4, 4, 16, 75]                       # 1 + 6, 0 + 4, 1 + 3, 4 + 12, 25 + 50 (not shown, kept for the test)
# earlier orders on the list: number, status, from, to
EARLIER = [('TO-0411', 'Open', 'Main shop', 'Truck 4'), ('TO-0410', 'Completed', 'Main shop', 'Truck 6'), ('TO-0409', 'Completed', 'Main shop', 'Truck 2')]
assert len(EARLIER) == 3 and 'TO-0412' not in [e[0] for e in EARLIER]

# ---- card 2: Planning, Plan by item: buy what the open orders are short ----
# SKU, on hand, open PO, open MO, open SO, materials needed, min stock level, min order qty, unit cost
PLAN = [('FLT-1625', 140, 0, 0, 20, 0, 60, 12, D('7.85')), ('TXV-3T', 1, 0, 0, 3, 0, 2, 4, D('86.40')),
        ('GV-24', 2, 0, 0, 1, 0, 3, 2, D('64.20')), ('SW-CN', 0, 0, 0, 2, 0, 1, 3, D('18.75'))]


def net(r, po=None):
    sku, oh, opo, omo, oso, mat, mn = r[:7]
    return (oh + (opo if po is None else po) + omo) - (oso + mat + mn)


NET = {r[0]: net(r) for r in PLAN}
assert NET == {'FLT-1625': 60, 'TXV-3T': -4, 'GV-24': -2, 'SW-CN': -3}
assert net(PLAN[1]) == 1 - 5 == -4                            # (1 + 0 + 0) - (3 + 0 + 2)
assert net(PLAN[3]) == 0 - 3 == -3                            # (0 + 0 + 0) - (2 + 0 + 1)
assert net(PLAN[2]) == 2 - 4 == -2                            # (2 + 0 + 0) - (1 + 0 + 3)
assert net(PLAN[0]) == 140 - 80 == 60                         # (140 + 0 + 0) - (20 + 0 + 60)
DEMAND = {r[0]: r[4] + r[5] for r in PLAN}
assert DEMAND == {'FLT-1625': 20, 'TXV-3T': 3, 'GV-24': 1, 'SW-CN': 2}   # total demand = open SO + materials needed
SORTED1 = [k for k, _ in sorted(NET.items(), key=lambda kv: kv[1])]
assert SORTED1 == ['TXV-3T', 'SW-CN', 'GV-24', 'FLT-1625']    # Net ascending, lowest first
TXV = PLAN[1]
BUY_QTY = TXV[7]
assert BUY_QTY == 4 and BUY_QTY == -NET['TXV-3T']             # the vendor minimum order quantity happens to equal the gap
BUY_COST = TXV[8]
BUY_TOTAL = BUY_QTY * BUY_COST
assert BUY_TOTAL == D('345.60')                               # 4 x 86.40 (Subtotal and Total)
NET_AFTER = net(TXV, po=BUY_QTY)
assert NET_AFTER == 0 and (0 + BUY_QTY) == 4                  # (1 + 4 + 0) - (3 + 0 + 2) = 0; total incoming 0 open MO + 4 open PO = 4
NET2 = dict(NET, **{'TXV-3T': NET_AFTER})
SORTED2 = [k for k, _ in sorted(NET2.items(), key=lambda kv: kv[1])]
assert SORTED2 == ['SW-CN', 'GV-24', 'TXV-3T', 'FLT-1625']    # TXV-3T moved down after Refresh
assert SORTED2[:2] == ['SW-CN', 'GV-24']                      # SW-CN and GV-24 are first now

# ---- card 3: count Truck 6 with the New adjustment wizard ----
# SKU, bin, qty before, unit, counted (set to). Order on the Select inventory step: the three that are off come first
TRUCK6 = [('CAP-455', 'TRK6', 7, 'ea', 5), ('FLT-1625', 'TRK6', 16, 'ea', 10), ('IGN-HS2', 'TRK6', 3, 'ea', 2),
          ('CON-30A', 'TRK6', 5, 'ea', 5), ('CU-38', 'TRK6', 60, 'ft', 60), ('TSP-7', 'TRK6', 2, 'ea', 2)]
assert len(TRUCK6) == 6                                       # 6 items at Truck 6
OFF = [t for t in TRUCK6 if t[4] != t[2]]
assert [t[0] for t in OFF] == ['CAP-455', 'FLT-1625', 'IGN-HS2'] and len(OFF) == 3   # 3 selected
assert [t[4] - t[2] for t in OFF] == [-2, -6, -1]             # 5 - 7, 10 - 16, 2 - 3
NET_UNITS = sum(t[4] - t[2] for t in OFF)
assert NET_UNITS == -9 and all(t[3] == 'ea' for t in OFF)     # -2 - 6 - 1 = -9 units, all ea so the sum is valid
ADJ_ITEMS = len(OFF)
assert ADJ_ITEMS == 3                                         # the list row Items column
ADJ_LIST = [('ADJ-0074', 'Dec 10', 'D. Reyes', 'Truck 6', ADJ_ITEMS, 'Used on job', 'Weekly truck count'),
            ('ADJ-0073', 'Dec 8', 'M. Okafor', 'Main shop', 4, 'Correction', 'Shelf C recount'),
            ('ADJ-0072', 'Dec 3', 'D. Reyes', 'Truck 4', 2, 'Used on job', 'Weekly truck count')]
BINS = {'Main shop': 5, 'Truck 2': 1, 'Truck 4': 1, 'Truck 6': 1}

# ---- card 4: receive at the supply counter without a PO, onto Truck 2 ----
RCV = ('PEX-12', 100, 0, 'ft')                                # SKU, accepted, rejected, unit
LINE_QTY = RCV[1] + RCV[2]
assert LINE_QTY == 100                                        # 100 + 0 = 100 ft
T2_BEFORE = 40
T2_AFTER = T2_BEFORE + RCV[1]
assert T2_AFTER == 140                                        # 40 + 100 (not shown, kept for the test)
POS = [('PO-5101', 'Cobalt Ridge HVAC Supply', 'Open', 'Awaiting shipment'), ('PO-5107', 'Birch Hollow Electrical Supply', 'Open', 'Receiving in progress'),
       ('PO-5112-M', 'Harbor Point Plumbing Supply', 'Closed', 'Received')]
NEW_PO = 'PO-5119-M'
assert NEW_PO not in [p[0] for p in POS] and NEW_PO.endswith('-M')

# extra Planning rows (covered items, so the four rows above stay first when sorted by Net): same Net formula
EXTRA = [('CON-30A', 90, 0, 0, 12, 0, 8), ('CAP-455', 121, 0, 0, 30, 0, 20), ('IGN-HS2', 96, 0, 0, 15, 0, 8), ('TSP-7', 110, 0, 0, 8, 0, 12),
         ('BV-34', 150, 0, 0, 20, 0, 30), ('FC-18', 300, 0, 0, 40, 0, 50), ('PEX-12', 400, 0, 0, 120, 0, 100), ('CU-38', 600, 0, 0, 150, 0, 200),
         ('CR-12', 500, 0, 0, 60, 0, 80), ('SP-8', 260, 0, 0, 40, 0, 20), ('DS-30', 210, 0, 0, 10, 0, 15), ('WN-B', 350, 0, 0, 60, 0, 50)]
assert [net(r) for r in EXTRA] == [70, 71, 73, 90, 100, 210, 180, 250, 360, 200, 185, 240]   # 90 - 20, 121 - 50, 96 - 23, 110 - 20, 150 - 50, 300 - 90, 400 - 220, 600 - 350, 500 - 140, 260 - 60, 210 - 25, 350 - 110
assert min(net(r) for r in EXTRA) > max(NET.values())                  # every extra row sorts after FLT-1625 (60)
assert len(PLAN) + len(EXTRA) == 16
