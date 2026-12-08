"""Every number the import and export cards show, asserted in Python before a card is built (build.py and the tests
import this module). The cards compute the same numbers in JavaScript from the same data; the tests then read them back
off the screen. All names, items, lots and quantities are invented sample data for Fennick Row Imports."""
from datetime import date, timedelta
from decimal import Decimal as D

# ---- card 1: receive a container against one PO (PO-5120), partial receipt with lots and bins ----
# lines: SKU, ordered cartons, counted in the container
PO = [('MG-12W', 180, 180), ('MG-12S', 120, 96), ('BW-6W', 150, 150), ('PL-10W', 140, 0)]
ORDERED = sum(x[1] for x in PO)
assert ORDERED == 590                                 # 180 + 120 + 150 + 140
RECEIVED = sum(x[2] for x in PO)
assert RECEIVED == 426                                # 180 + 96 + 150 + 0
OPEN = [x[1] - x[2] for x in PO]
assert OPEN == [0, 24, 0, 140] and sum(OPEN) == 164   # 24 + 140
assert RECEIVED + sum(OPEN) == ORDERED                # 426 + 164 = 590
# lots and bins: SKU, lot, cartons, bin
LOTS = [('MG-12W', 'BF-2609', 180, 'R-02-1'), ('MG-12S', 'BF-2610', 96, 'R-02-2'),
        ('BW-6W', 'BF-2611A', 90, 'R-04-1'), ('BW-6W', 'BF-2611B', 60, 'R-04-2')]
assert 90 + 60 == 150                                 # BW-6W came in two lots
assert sum(l[2] for l in LOTS) == RECEIVED            # 180 + 96 + 90 + 60 = 426
for sku, _, got in PO:
    assert sum(l[2] for l in LOTS if l[0] == sku) == got
assert len({l[3] for l in LOTS}) == 4 and len(LOTS) == 4
SHORT = [x for x in PO if 0 < x[2] < x[1]]
assert [x[0] for x in SHORT] == ['MG-12S']            # 24 short, stays open on the PO
MG12S_BEFORE = 38
assert MG12S_BEFORE + 96 == 134                       # On Hand after the receipt
assert 120 - 96 == 24                                 # Incoming left on PO-5120
assert 134 - 50 == 84                                 # MG-12S Available: 134 on hand, 50 committed
assert 38 + 96 == 134                                 # lots BF-2534 (Oct 20) and BF-2610 (Dec 8)
assert (date(2026, 12, 8) - date(2026, 10, 2)).days == 67   # PO-5120 ordered Oct 2, expected Dec 8

# ---- card 2: stock on the water, CP-24E by expected date ----
ON_HAND = 62
# (date, document, change) in date order; sales orders take, purchase orders add
EVENTS = [('Dec 10', 'SO-2231', -40), ('Dec 16', 'SO-2236', -60), ('Dec 18', 'PO-5114', 120),
          ('Jan 6', 'PO-5127', 100), ('Jan 12', 'SO-2240', -60), ('Feb 2', 'PO-5133', 80)]
COMMITTED = -sum(c for _, d, c in EVENTS if d.startswith('SO'))
INCOMING = sum(c for _, d, c in EVENTS if d.startswith('PO'))
assert COMMITTED == 160                               # 40 + 60 + 60
assert INCOMING == 300                                # 120 + 100 + 80


def running(events):
    out, b = [], ON_HAND
    for e in events:
        b += e[2]
        out.append(b)
    return out


BEFORE = running(EVENTS)
assert BEFORE == [22, -38, 82, 182, 122, 202]         # 62 - 40, -60, +120, +100, -60, +80
assert min(BEFORE) == -38 and BEFORE[1] == -38        # SO-2236 on Dec 16 is 38 short
assert ON_HAND - COMMITTED + INCOMING == 202
# SO-2236 Ship By moves from Dec 16 to Dec 19, the day after PO-5114 is expected (Dec 18)
AFTER_EV = [EVENTS[0], EVENTS[2], ('Dec 19', 'SO-2236', -60)] + EVENTS[3:]
AFTER = running(AFTER_EV)
assert AFTER == [22, 142, 82, 182, 122, 202]          # never below zero
assert min(AFTER) == 22 and AFTER[-1] == BEFORE[-1]
assert date(2026, 12, 19) - date(2026, 12, 18) == timedelta(days=1)
assert ON_HAND - 40 == 22                             # available for SO-2236 before the container lands
PO5114 = [('CP-24E', 120), ('FP-28E', 80), ('CS-3E', 60)]
assert sum(x[1] for x in PO5114) == 260
assert PO5114[0][1] == EVENTS[2][2]

# ---- card 3: reorder around a 75 day lead time (Tessaro Glass Works) ----
LEAD = 75
TODAY = date(2026, 12, 8)
EXPECTED = TODAY + timedelta(days=LEAD)
assert EXPECTED == date(2027, 2, 21)                  # 23 days to Dec 31, 31 in January, 21 in February
assert 23 + 31 + 21 == 75
# SKU, on hand, committed, incoming, min stock level, cost a carton
CRIT = [('GJ-1L', 48, 30, 0, 140, D('43.20')), ('GJ-2L', 35, 20, 40, 110, D('58.80')), ('GC-4S', 26, 12, 0, 60, D('36.50'))]
SUG = [mn - (oh - cm + inc) for _, oh, cm, inc, mn, _ in CRIT]
assert SUG == [122, 55, 46] and sum(SUG) == 223       # 140 - 18, 110 - 55, 60 - 14
assert sum(x[1] for x in CRIT) == 109                 # on hand 48 + 35 + 26
assert sum(x[2] for x in CRIT) == 62                  # committed 30 + 20 + 12
assert sum(x[3] for x in CRIT) == 40                  # incoming: GJ-2L on PO-5129 (Jan 20)
AMT = [q * x[5] for q, x in zip(SUG, CRIT)]
assert AMT == [D('5270.40'), D('3234.00'), D('1679.00')]
assert sum(AMT) == D('10183.40')
# GJ-1L: how the buyer set the min stock level to cover the lead time
SOLD_90 = 150
assert SOLD_90 / 3 == 50                              # 50 cartons a month
assert 50 * D('2.5') == 125 and 125 + 15 == CRIT[0][4]  # 75 days of sales + 15 safety = 140
assert CRIT[0][1] - CRIT[0][2] == 18                  # GJ-1L available

# ---- card 2, more numbers on screen ----
# open POs by expected (cartons on each): PO-5114 is 120 + 80 + 60; PO-5120 shows its 164 still open from card 1
OPEN_POS = {'PO-5114': 260, 'PO-5127': 100 + 90 + 40, 'PO-5129': 40 + 120 + 60, 'PO-5133': 80 + 70, 'PO-5136': 300, 'PO-5120': sum(OPEN)}
assert OPEN_POS == {'PO-5114': 260, 'PO-5127': 230, 'PO-5129': 220, 'PO-5133': 150, 'PO-5136': 300, 'PO-5120': 164}
assert len(OPEN_POS) == 6 == 2 + 3 + 1                # Shipped 2, Awaiting Shipment 3, Receiving In Progress 1
assert (date(2026, 12, 18) - date(2026, 10, 19)).days == 60   # PO-5114 ordered Oct 19, 60 day lead time
SO2236 = [('CP-24E', 60), ('FP-28E', 30), ('KT-2E', 24)]
assert sum(x[1] for x in SO2236) == 114
assert SO2236[0][1] == -EVENTS[1][2]
assert -BEFORE[1] == 38 and ON_HAND - 40 - 60 == -38
# on screen a balance below zero shows as 'N short' with a Short chip, never as a negative number
SHOWN_BEFORE = ['%d short' % -b if b < 0 else str(b) for b in BEFORE]
assert SHOWN_BEFORE == ['22', '38 short', '82', '182', '122', '202']

# ---- card 3, more numbers on screen ----
VENDORS = [('Tessaro Glass Works', 75, 1), ('Pellwood Bamboo Goods', 70, 1), ('Brightfold Ceramics Co.', 67, 1),
           ('Orvane Enamel Works', 60, 3), ('Harlan Carton Supply', 10, 0)]
assert sum(v[2] for v in VENDORS) == len(OPEN_POS) == 6   # the Open POs tile
assert VENDORS[2][1] == 67 and VENDORS[3][1] == 60         # the same lead times cards 1 and 2 show
assert [v[1] for v in VENDORS] == sorted([v[1] for v in VENDORS], reverse=True)
assert OPEN_POS['PO-5129'] == 40 + 120 + 60 and CRIT[1][3] == 40   # GJ-2L 40, GB-500 120, GC-6S 60
