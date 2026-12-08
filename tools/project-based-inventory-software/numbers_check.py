"""Every number the four field service cards show, asserted in Python before a card is built (build.py and the tests
import this module). The cards compute the same numbers in JavaScript from the same data; the tests then read them back
off the screen. All names, items and quantities are invented sample data for Halden Creek Mechanical. Every truck is a
bin under the one warehouse address, Main shop."""
from decimal import Decimal as D

# ---- card 1: restock Truck 4 from the warehouse (transfer order TO-1182) ----
# lines in bin order: SKU, from bin, qty, unit, warehouse on hand before, Truck 4 on hand before
TO = [('CAP-4545', 'A-07', 6, 'ea', 38, 1), ('CON-30', 'A-09', 4, 'ea', 22, 0), ('IGN-HS', 'B-02', 3, 'ea', 15, 1),
      ('FLT-162', 'C-11', 12, 'ea', 140, 4), ('CU-38', 'D-04', 50, 'ft', 600, 25)]
assert len(TO) == 5
assert [t[1] for t in TO] == sorted(t[1] for t in TO)        # picked in bin order
EA = sum(t[2] for t in TO if t[3] == 'ea')
FT = sum(t[2] for t in TO if t[3] == 'ft')
assert EA == 25 and FT == 50                                  # 6 + 4 + 3 + 12 = 25 ea, plus 50 ft
assert TO[0][2] == 6 and sum(t[2] for t in TO[1:] if t[3] == 'ea') == 19   # scan picks 6, Pick All (4) the rest
WH_AFTER = [t[4] - t[2] for t in TO]
TR_AFTER = [t[5] + t[2] for t in TO]
assert WH_AFTER == [32, 18, 12, 128, 550]                     # 38 - 6, 22 - 4, 15 - 3, 140 - 12, 600 - 50
assert TR_AFTER == [7, 4, 4, 16, 75]                          # 1 + 6, 0 + 4, 1 + 3, 4 + 12, 25 + 50
assert all(w >= 0 for w in WH_AFTER)
# Truck 4 after the transfer: the 5 restocked items plus three that did not move
TRUCK4_OTHER = [('TSP-7', 2, 'ea'), ('WN-B', 5, 'box'), ('FC-18', 2, 'ea')]
assert len(TO) + len(TRUCK4_OTHER) == 8

# ---- card 2: buy what the open work is short (PO-3071, receive into STG-1) ----
# SKU, on hand, committed, incoming, unit cost
CRIT = [('TXV-3T', 1, 3, 0, D('86.40')), ('DSC-60', 0, 2, 0, D('24.75')), ('CP-115', 1, 2, 0, D('58.90'))]
SHORT = [c - o - i for _, o, c, i, _ in CRIT]
assert SHORT == [2, 2, 1]
assert sum(SHORT) == 5                                        # 2 + 2 + 1
AMTS = [q * c[4] for q, c in zip(SHORT, CRIT)]
assert AMTS == [D('172.80'), D('49.50'), D('58.90')]
PO_TOTAL = sum(AMTS)
assert PO_TOTAL == D('281.20')                                # 172.80 + 49.50 + 58.90
OH_AFTER = [c[1] + q for q, c in zip(SHORT, CRIT)]
assert OH_AFTER == [3, 2, 2] == [c[2] for c in CRIT]          # on hand now covers what is committed
# SO-20417 (the rooftop unit swap) commits TXV-3T 2, DSC-60 1, CP-115 1; other open orders the rest
JOB = {'TXV-3T': 2, 'DSC-60': 1, 'CP-115': 1}
assert all(JOB[c[0]] <= c[2] for c in CRIT)

# ---- card 3: count Truck 6 ----
# SKU, system, counted, unit, standard cost (not shown on the card: adjustments carry no verified value)
COUNT = [('FLT-162', 16, 10, 'ea', D('7.85')), ('CAP-4545', 7, 5, 'ea', D('18.40')), ('CON-30', 4, 4, 'ea', D('21.10')),
         ('IGN-HS', 3, 3, 'ea', D('16.25')), ('FC-18', 4, 5, 'ea', D('9.60')), ('CU-38', 75, 75, 'ft', D('1.12')),
         ('TSP-7', 2, 2, 'ea', D('64.00')), ('WN-B', 6, 6, 'box', D('6.40'))]
assert len(COUNT) == 8
VAR = [(s, n - o, c) for s, o, n, _, c in COUNT if n != o]
assert [(v[0], v[1]) for v in VAR] == [('FLT-162', -6), ('CAP-4545', -2), ('FC-18', 1)]
assert len(COUNT) - len(VAR) == 5                             # 5 match + 3 differ = 8
NET = sum(v[1] for v in VAR)
assert NET == -7                                              # -6 - 2 + 1
assert sum(-v[1] for v in VAR if v[1] < 0) == 8 and sum(v[1] for v in VAR if v[1] > 0) == 1   # 8 short units, 1 over
REASONS = {'FLT-162': 'Used on Job', 'CAP-4545': 'Used on Job', 'FC-18': 'Cycle Count'}
assert sum(1 for v in VAR if v[1] < 0) == 2                   # the Used on Job option codes the two short rows

# ---- card 4: receive at the vendor counter without a PO, onto Truck 2 ----
# SKU, qty, unit, standard cost (not shown on the card), Truck 2 on hand before
RCV = [('FC-18', 4, 'ea', D('9.60'), 1), ('BV-34', 3, 'ea', D('12.25'), 0), ('PEX-12', 100, 'ft', D('0.42'), 40),
       ('CR-12', 2, 'bag', D('8.90'), 1)]
assert len(RCV) == 4
RCV_EA = sum(q for _, q, u, _, _ in RCV if u == 'ea')
assert RCV_EA == 7                                            # 4 + 3 fittings and valves
T2_AFTER = [b + q for _, q, _, _, b in RCV]
assert T2_AFTER == [5, 3, 140, 3]                             # 1 + 4, 0 + 3, 40 + 100, 1 + 2
# FC-18 standard cost is the same in cards 3 and 4
assert dict((c[0], c[4]) for c in COUNT)['FC-18'] == RCV[0][3]
