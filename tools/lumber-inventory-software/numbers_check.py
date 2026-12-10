"""Every number the four lumber distributor cards show, asserted in Python before a card is built (build.py and the tests
import this module). The cards compute the same numbers in JavaScript from the same data; the tests then read them back
off the screen. All names, items and quantities are invented sample data for Cedar Ridge Building Supply.
Units: card 1 is in pcs only. Card 2 prices are per each (pcs or ea). Card 3 shows board feet (bf) on the purchase side
only (PO, vendor item, receiving dialog); stock, labels and cost per UoM are in pcs. Card 4 uses each item's stock unit.
Nothing on a sales screen converts between units and nothing is cut to length."""
from decimal import Decimal as D

# ---- card 1: receive a mill shipment bundle by bundle (RCV-2043, PO-6120) ----
C1_LINES = [('SP-2X4-08', '2x4 x 8 ft stud', 600), ('SP-2X10-16', '2x10 x 16 ft', 240)]
C1_ORDERED = sum(x[2] for x in C1_LINES)
assert C1_ORDERED == 840                                  # 600 + 240
# bundles received on the first line: lot (the mill's bundle tag), pcs, bin, label
C1_BUNDLES = [('NS-30417', 150, 'Bay C2', 50211), ('NS-30418', 150, 'Bay C3', 50212)]
assert len({b[0] for b in C1_BUNDLES}) == 2 and len({b[3] for b in C1_BUNDLES}) == 2
C1_AFTER1 = C1_BUNDLES[0][1]
C1_AFTER2 = C1_BUNDLES[0][1] + C1_BUNDLES[1][1]
assert C1_AFTER1 == 150 and C1_AFTER2 == 300              # 150, then 150 + 150
C1_OPEN = C1_LINES[0][2] - C1_AFTER2
assert C1_OPEN == 300                                     # 600 - 300 pcs still on the line
assert C1_LINES[1][2] - 0 == 240                          # SP-2X10-16 untouched: 0 of 240
# receiving tickets on the start list: ticket, PO, vendor, items, received %, fulfillment status
C1_LIST = [('RCV-2043', 'PO-6120', 'Northfork Sawmill', 2, 0, 'Shipped'), ('RCV-2044', 'PO-6126', 'Alder Gate Millwork', 3, 0, 'Awaiting shipment'),
           ('RCV-2046', 'PO-6131', 'Northfork Sawmill', 1, 0, 'Awaiting shipment'), ('RCV-2047', 'PO-6133', 'Harlan Creek Mill', 2, 0, 'Awaiting shipment')]
assert C1_LIST[0][3] == len(C1_LINES)

# ---- card 2: contractor and trade price lists (Trade framers, Q-1087, SO-30412) ----
DISC = D('0.10')                                          # Adjust all: Discount, Percent, 10
# items on the list: SKU, name, default price, manual override or None
C2_ITEMS = [('SP-2X6-12', '2x6 x 12 ft', D('11.40'), None), ('SP-2X8-12', '2x8 x 12 ft', D('15.60'), None),
            ('OSB-716', '7/16 in OSB panel, 4 x 8 ft', D('13.80'), D('12.25')), ('TR-CED-08', 'Trim board, 1x4 x 8 ft', D('9.20'), None)]


def eff(default, override):
    return override if override is not None else (default * (1 - DISC)).quantize(D('0.01'))


C2_PRICE = {s: eff(d, o) for s, _, d, o in C2_ITEMS}
assert C2_PRICE == {'SP-2X6-12': D('10.26'), 'SP-2X8-12': D('14.04'), 'OSB-716': D('12.25'), 'TR-CED-08': D('8.28')}
for s, _, d, o in C2_ITEMS:                               # the 10% prices are exact, no rounding hidden on screen
    if o is None:
        assert d * D('0.90') == C2_PRICE[s]
assert D('11.40') * D('0.90') == D('10.26') and D('15.60') * D('0.90') == D('14.04') and D('9.20') * D('0.90') == D('8.28')
assert D('13.80') * D('0.90') == D('12.42') != C2_PRICE['OSB-716']   # the override beats the 10% rule
# the quote lines: SKU, quantity, unit
C2_Q = [('SP-2X6-12', 180, 'pcs'), ('SP-2X8-12', 96, 'pcs'), ('OSB-716', 40, 'ea'), ('TR-CED-08', 60, 'pcs')]
C2_LINES = [q * C2_PRICE[s] for s, q, _ in C2_Q]
assert C2_LINES == [D('1846.80'), D('1347.84'), D('490.00'), D('496.80')]   # 180 x 10.26, 96 x 14.04, 40 x 12.25, 60 x 8.28
C2_TOTAL = sum(C2_LINES)
assert C2_TOTAL == D('4181.44')                           # 1,846.80 + 1,347.84 + 490.00 + 496.80
assert sum(q for _, q, _ in C2_Q) == 376                  # 180 + 96 + 40 + 60
# internal check, not on screen: at default prices the same lines are 4,653.60
C2_DEFAULT = sum(q * d for (s, q, _), (_, _, d, _o) in zip(C2_Q, C2_ITEMS))
assert C2_DEFAULT == D('4653.60') and C2_DEFAULT - C2_TOTAL == D('472.16')
# price lists table: name, status, item count, customer count
C2_LISTS = [('Trade framers', 'Active', 4, 3), ('Deck builders', 'Active', 6, 2), ('Remodelers', 'Inactive', 3, 0),
            ('Roofing crews', 'Active', 5, 2), ('Cabinet shops', 'Inactive', 2, 0), ('Siding crews', 'Active', 4, 1),
            ('Fence builders', 'Active', 3, 2), ('Insulation installers', 'Active', 2, 1), ('Window installers', 'Inactive', 3, 0),
            ('Property managers', 'Active', 8, 4), ('Landscapers', 'Active', 5, 3), ('Masonry crews', 'Active', 3, 1)]
assert C2_LISTS[0][2] == len(C2_ITEMS)
# quotes on the Open tab: quote, date, customer, status, items, total (only Q-1087 is opened)
C2_QUOTES = [('Q-1087', 'Dec 8', 'Pinecrest Framing', 'Sent', 4, C2_TOTAL), ('Q-1088', 'Dec 8', 'Alder Gate Builders', 'Draft', 2, D('1284.50')),
             ('Q-1085', 'Dec 5', 'Marlow Roofing and Frame', 'Sent', 3, D('2760.00')), ('Q-1084', 'Dec 5', 'Fernhill Decks', 'Sent', 5, D('3412.75')),
             ('Q-1083', 'Dec 4', 'Brookline Remodeling', 'Draft', 1, D('618.20')), ('Q-1081', 'Dec 3', 'Northgate Cabinets', 'Sent', 2, D('942.00')),
             ('Q-1079', 'Dec 2', 'Stoneway Fence', 'Sent', 3, D('1875.30')), ('Q-1078', 'Dec 2', 'Larkspur Property Group', 'Draft', 6, D('5120.00')),
             ('Q-1076', 'Dec 1', 'Ridgeview Siding', 'Sent', 2, D('1390.40')), ('Q-1074', 'Nov 30', 'Hollis Landscaping', 'Sent', 4, D('2205.60'))]
assert C2_QUOTES[0][5] == D('4181.44') and C2_QUOTES[0][4] == len(C2_Q) == 4
C2_CUSTOMERS = ['Pinecrest Framing', 'Alder Gate Builders', 'Marlow Roofing and Frame']
assert C2_LISTS[0][3] == len(C2_CUSTOMERS) == 3

# ---- card 3: buy in board feet, receive as pieces (RCV-2051, PO-6144) ----
# line: SKU, name, vendor SKU, thickness in, width in, length ft, expected bf, price per bf, received bf, lot, bin, label
C3 = [('SP-2X10-12', '2x10 x 12 ft', 'HC-2102', 2, 10, 12, 6000, D('0.72'), 2000, 'HC-5521', 'Bay D1', 50231),
      ('SP-2X12-16', '2x12 x 16 ft', 'HC-2124', 2, 12, 16, 6400, D('0.81'), 1600, 'HC-5522', 'Bay D2', 50232)]
C3_BFPC = [t * w * l // 12 for _, _, _, t, w, l, *_ in C3]
for _, _, _, t, w, l, *_ in C3:
    assert t * w * l % 12 == 0
assert C3_BFPC == [20, 32]                                # 2 x 10 x 12 / 12 = 20 bf, 2 x 12 x 16 / 12 = 32 bf
C3_PCS = [x[8] // r for x, r in zip(C3, C3_BFPC)]
for x, r in zip(C3, C3_BFPC):
    assert x[8] % r == 0
assert C3_PCS == [100, 50]                                # 2,000 / 20 and 1,600 / 32
C3_FULL = [x[6] // r for x, r in zip(C3, C3_BFPC)]
assert C3_FULL == [300, 200]                              # 6,000 / 20 and 6,400 / 32 if fully received
C3_COST = [x[7] * r for x, r in zip(C3, C3_BFPC)]
assert C3_COST == [D('14.40'), D('25.92')]                # 0.72 x 20 and 0.81 x 32 per piece
assert C3_PCS[0] * C3_COST[0] == D('1440.00') == C3[0][8] * C3[0][7]    # 100 x 14.40 = 2,000 x 0.72
assert C3_PCS[1] * C3_COST[1] == D('1296.00') == C3[1][8] * C3[1][7]    # 50 x 25.92 = 1,600 x 0.81
# internal check, not on screen: the PO
assert C3[0][6] * C3[0][7] == D('4320.00') and C3[1][6] * C3[1][7] == D('5184.00')
assert C3[0][6] * C3[0][7] + C3[1][6] * C3[1][7] == D('9504.00') and C3[0][6] + C3[1][6] == 12400
# older labels already in stock on the Serialized list: label, SKU, pcs, cost per piece, bin
C3_OLD = [(49872, 'SP-2X10-12', 60, D('14.40'), 'Bay D1'), (49910, 'SP-2X12-16', 40, D('25.92'), 'Bay D2')]

# ---- card 4: pre-framed wall panel made from yard stock (SO-30451, MO 4172) ----
# BOM per panel: SKU, name, qty per panel, unit, unit cost, picks (label, qty) oldest first
C4_BOM = [('ST-9258', 'Stud, 2x4 x 92 5/8 in', 9, 'pcs', D('3.60'), [(48110, 24), (48265, 12)]),
          ('PL-2X4-10', 'Plate, 2x4 x 10 ft', 3, 'pcs', D('6.40'), [(48140, 12)]),
          ('SH-716-48', 'Sheathing, 7/16 in OSB, 4 x 8 ft', 3, 'pcs', D('13.10'), [(48190, 12)]),
          ('FN-3IN', 'Framing nails, 3 in', 2, 'lb', D('2.20'), [(48205, 8)])]
C4_QTY = 4
C4_NEED = [b[2] * C4_QTY for b in C4_BOM]
assert C4_NEED == [36, 12, 12, 8]                         # 9 x 4, 3 x 4, 3 x 4, 2 x 4
for b, n in zip(C4_BOM, C4_NEED):
    assert sum(q for _, q in b[5]) == n
assert 24 + 12 == 36                                      # ST-9258 FIFO: label 48110 (oldest) 24, then label 48265 12
C4_PER_PANEL = sum(b[2] * b[4] for b in C4_BOM)
assert [b[2] * b[4] for b in C4_BOM] == [D('32.40'), D('19.20'), D('39.30'), D('4.40')]
assert C4_PER_PANEL == D('95.30')                         # 32.40 + 19.20 + 39.30 + 4.40
C4_COSTS = [n * b[4] for b, n in zip(C4_BOM, C4_NEED)]
assert C4_COSTS == [D('129.60'), D('76.80'), D('157.20'), D('17.60')]
C4_MATERIAL = sum(C4_COSTS)
assert C4_MATERIAL == D('381.20') == C4_QTY * C4_PER_PANEL   # 129.60 + 76.80 + 157.20 + 17.60 = 4 x 95.30
C4_ONHAND_BEFORE = 0                                      # Unavailable: 0 on hand of 4 ordered
C4_LABEL = 51240
# order items start list: order, customer, status, item, qty, ship by, availability
C4_ROWS = [('SO-30451', 'Ridgeline Homes', 'Unfulfilled', 'WP-8X10', 'Wall panel, 8 x 10 ft', 4, 'Jan 12', 'Unavailable'),
           ('SO-30447', 'Alder Gate Builders', 'Unfulfilled', 'SP-2X6-12', '2x6 x 12 ft', 120, 'Jan 8', 'Fully available'),
           ('SO-30449', 'Pinecrest Framing', 'Unfulfilled', 'SH-716-48', 'Sheathing, 7/16 in OSB, 4 x 8 ft', 60, 'Jan 9', 'Partially available'),
           ('SO-30453', 'Marlow Roofing and Frame', 'Unfulfilled', 'TR-CED-08', 'Trim board, 1x4 x 8 ft', 80, 'Jan 14', 'Fully available')]
assert C4_ROWS[0][5] == C4_QTY

# labels in stock for each BOM item, oldest first: label, qty left (the FIFO picks above take from the front)
C4_STOCK = {'ST-9258': [(48110, 24), (48265, 60)], 'PL-2X4-10': [(48140, 40)], 'SH-716-48': [(48190, 30)], 'FN-3IN': [(48205, 25)]}
C4_AVAIL = {k: sum(q for _, q in v) for k, v in C4_STOCK.items()}
assert C4_AVAIL == {'ST-9258': 84, 'PL-2X4-10': 40, 'SH-716-48': 30, 'FN-3IN': 25}   # 24 + 60 = 84
for b, n in zip(C4_BOM, C4_NEED):
    assert C4_AVAIL[b[0]] >= n                            # every component is on hand for 4 panels
    # picks follow the label order and take the oldest label empty first
    labels = [l for l, _ in C4_STOCK[b[0]]]
    assert [l for l, _ in b[5]] == labels[:len(b[5])]
    for (l, q), (_, have) in zip(b[5][:-1], C4_STOCK[b[0]]):
        assert q == have                                   # all but the last pick empty their label (ST-9258: 24 of 24)
assert C4_STOCK['ST-9258'][0][1] == C4_BOM[0][5][0][1] == 24
# more order items on the start list (fill): order, customer, status, SKU, name, qty, ship by, availability
C4_ROWS += [('SO-30455', 'Brookline Remodeling', 'Unfulfilled', 'OSB-716', '7/16 in OSB panel, 4 x 8 ft', 48, 'Jan 14', 'Fully available'),
            ('SO-30456', 'Stoneway Fence', 'Unfulfilled', 'SP-2X8-12', '2x8 x 12 ft', 200, 'Jan 15', 'Partially available'),
            ('SO-30458', 'Hollis Landscaping', 'Unfulfilled', 'SP-2X6-12', '2x6 x 12 ft', 90, 'Jan 15', 'Fully available'),
            ('SO-30460', 'Larkspur Property Group', 'Unfulfilled', 'TR-CED-08', 'Trim board, 1x4 x 8 ft', 150, 'Jan 16', 'Fully available'),
            ('SO-30461', 'Fernhill Decks', 'Unfulfilled', 'SH-716-48', 'Sheathing, 7/16 in OSB, 4 x 8 ft', 36, 'Jan 16', 'Unavailable'),
            ('SO-30463', 'Ridgeview Siding', 'Unfulfilled', 'SP-2X4-08', '2x4 x 8 ft stud', 300, 'Jan 17', 'Fully available'),
            ('SO-30464', 'Northgate Cabinets', 'Unfulfilled', 'OSB-716', '7/16 in OSB panel, 4 x 8 ft', 24, 'Jan 17', 'Fully available'),
            ('SO-30466', 'Pinecrest Framing', 'Unfulfilled', 'SP-2X6-12', '2x6 x 12 ft', 160, 'Jan 18', 'Partially available')]
assert len(C4_ROWS) == 12 and len({r[0] for r in C4_ROWS}) == 12
