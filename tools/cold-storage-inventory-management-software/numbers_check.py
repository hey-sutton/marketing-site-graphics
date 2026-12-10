"""Every number the four cold storage cards show, asserted in Python before a card is built (build.py and the tests
import this module). The cards compute the same numbers in JavaScript from the same data; the tests then read them back
off the screen. All names, items, lots and quantities are invented sample data for Pellow Creek Cold Storage."""
from datetime import date

# ---- card 1: receive a delivery against a purchase order (PO-3318, ticket RCV-0207) ----
# PO lines: SKU, item, cases expected
PO = [('SA-14', 'Salmon portions', 60), ('HB-16', 'Hash brown patties', 40)]
EXPECTED = sum(x[2] for x in PO)
assert EXPECTED == 100                                # 60 + 40
RCV_QTY = 60                                          # SA-14 is accepted in full; HB-16 has not arrived
assert RCV_QTY == PO[0][2]
OPEN_QTY = PO[1][2] - 0
assert OPEN_QTY == 40
assert RCV_QTY + OPEN_QTY == EXPECTED == 100          # 60 received + 40 still expected
# the Receiving list shows Received % as the average of each line's share received, not cases received over cases
# expected: (60 / 60 + 0 / 40) / 2 = 50%, so the list shows 50% and not 60%
PCT_BEFORE = round(sum(0 / x[2] for x in PO) / len(PO) * 100)
PCT_AFTER = round((RCV_QTY / PO[0][2] + 0 / PO[1][2]) / len(PO) * 100)
assert PCT_BEFORE == 0 and PCT_AFTER == 50
LOT, EXP, BIN, LABEL = 'MS-2611A', 'Feb 9, 2028', 'F1-03', '71802'
# the Awaiting Shipment tab: PO, vendor, items, PO status
POS = [('PO-3318', 'Marrowby Seafood', 2, 'Sent'), ('PO-3321', 'Dunmere Foods', 1, 'Open'), ('PO-3324', 'Alderwick Produce', 3, 'Sent')]
assert len(POS) == 3 and POS[0][2] == len(PO)
LIST_ROWS = len(POS) + 9                              # the list also shows 9 more purchase orders awaiting shipment, all at 0%
assert LIST_ROWS == 12


# ---- card 2: count a freezer with a bulk adjustment (ADJ-0188, Freezer 2, bin F2-04) ----
# the 6 labels at Freezer 2: label, item, SKU, bin, qty in stock
FZ = [('71244', 'Salmon portions', 'SA-14', 'F2-01', 60), ('71262', 'Turkey breast roasts', 'TK-12', 'F2-02', 40),
      ('71275', 'Chicken tenders', 'CK-22', 'F2-03', 36), ('71290', 'Chicken tenders', 'CK-22', 'F2-04', 48),
      ('71301', 'Edamame', 'ED-18', 'F2-04', 64), ('71318', 'Hash brown patties', 'HB-16', 'F2-04', 30)]
assert len(FZ) == 6
BINQ = [x for x in FZ if x[3] == 'F2-04']
BEFORE = sum(x[4] for x in BINQ)
assert BEFORE == 142                                  # 48 + 64 + 30
COUNT = {'71290': 45, '71318': 32}                    # counted: the two pallets that are off. 71301 matched, so it is not adjusted
CHG = {k: COUNT[k] - next(x[4] for x in FZ if x[0] == k) for k in COUNT}
assert CHG == {'71290': -3, '71318': 2}               # 45 - 48, 32 - 30
NET = sum(CHG.values())
assert NET == -1                                      # -3 + 2
AFTER = {x[0]: COUNT.get(x[0], x[4]) for x in BINQ}
assert AFTER == {'71290': 45, '71301': 64, '71318': 32}
assert sum(AFTER.values()) == 141 == BEFORE + NET     # 45 + 64 + 32 = 141, 142 - 1 = 141
ADJ_NO, ADJ_ITEMS = 'ADJ-0188', len(COUNT)
assert ADJ_ITEMS == 2

# ---- card 3: hold and release a damaged pallet label (CK-22, label 71204) ----
# labels: label, lot, expiration, bin, cases
CK = [('71190', 'CT-2609', 'Sep 14, 2027', 'F1-02', 60), ('71204', 'CT-2611', 'Nov 3, 2027', 'F1-04', 24),
      ('71213', 'CT-2611', 'Nov 3, 2027', 'F1-04', 96), ('71220', 'CT-2612', 'Dec 1, 2027', 'F1-06', 72),
      ('71236', 'CT-2612', 'Dec 1, 2027', 'F1-06', 48), ('71249', 'CT-2701', 'Jan 12, 2028', 'F1-07', 80)]
assert len(CK) == 6
IN_STOCK = sum(x[4] for x in CK)
assert IN_STOCK == 380                                # 60 + 24 + 96 + 72 + 48 + 80
EXPECTED3, COMMITTED = 0, 100
HELD = 24                                             # label 71204
assert CK[1][0] == '71204' and CK[1][4] == HELD
AVAIL_BEFORE = IN_STOCK - (0 + COMMITTED)
AVAIL_HELD = IN_STOCK - (HELD + COMMITTED)
AVAIL_AFTER = IN_STOCK - (0 + COMMITTED)
assert AVAIL_BEFORE == 280                            # 380 - (0 + 100)
assert AVAIL_HELD == 256                              # 380 - (24 + 100)
assert AVAIL_AFTER == 280 == AVAIL_BEFORE             # released: back to 380 - (0 + 100)
ACTIVE_HELD = IN_STOCK - HELD
assert ACTIVE_HELD == 356 and len(CK) - 1 == 5        # 380 - 24 = 356 cs in 5 labels on the Active tab while held

# ---- card 4: split a pallet (TK-12, label 71411) ----
# labels: label, lot, expiration, bin, received date, cases. Age in days = days from the received date to Dec 10, 2026
TODAY = date(2026, 12, 10)
TK = [('71452', 'TK-2612', 'Dec 1, 2027', 'F3-05', date(2026, 11, 25), 60), ('71437', 'TK-2611', 'Nov 12, 2027', 'F3-02', date(2026, 11, 4), 60),
      ('71411', 'TK-2610', 'Oct 28, 2027', 'F3-01', date(2026, 10, 14), 48)]
AGES = [(TODAY - x[4]).days for x in TK]
assert AGES == [15, 36, 57]                           # Nov 25 = 15, Nov 4 = 36, Oct 14 = 57
OLDEST = max(TK, key=lambda x: (TODAY - x[4]).days)
assert OLDEST[0] == '71411'
SORTED = sorted(TK, key=lambda x: x[4])               # Age in days sorts on the created date: oldest first
assert [x[0] for x in SORTED] == ['71411', '71437', '71452']
SPLIT, NEW_LABEL, NEW_BIN = 18, '71463', 'DK-02'
LEFT4 = OLDEST[5] - SPLIT
assert LEFT4 == 30                                    # 48 - 18
assert LEFT4 + SPLIT == OLDEST[5] == 48               # 30 + 18 = 48, the same stock as before the split
# the labels list is not filtered: nine newer labels of other items sit above the three turkey labels in the default order
# (newest label first), and all nine are younger than 15 days, so sorting by Age in days, oldest first, puts the three turkey
# labels on top: label, SKU, item, lot, expiration, bin, received date, cases
OTH = [('71461', 'CK-22', 'Chicken tenders', 'CT-2612', 'Dec 1, 2027', 'F1-06', date(2026, 12, 8), 72),
       ('71460', 'SA-14', 'Salmon portions', 'MS-2612B', 'Feb 20, 2028', 'F1-03', date(2026, 12, 6), 60),
       ('71459', 'ED-18', 'Edamame', 'ED-2611', 'Jan 15, 2028', 'F2-04', date(2026, 12, 4), 64),
       ('71458', 'HB-16', 'Hash brown patties', 'HB-2612', 'Mar 2, 2028', 'F2-05', date(2026, 12, 3), 40),
       ('71457', 'CK-22', 'Chicken tenders', 'CT-2612', 'Dec 1, 2027', 'F1-06', date(2026, 12, 2), 48),
       ('71456', 'SA-14', 'Salmon portions', 'MS-2611A', 'Feb 9, 2028', 'F1-03', date(2026, 12, 1), 60),
       ('71455', 'ED-18', 'Edamame', 'ED-2611', 'Jan 15, 2028', 'F2-04', date(2026, 11, 30), 64),
       ('71453', 'CK-22', 'Chicken tenders', 'CT-2611', 'Nov 3, 2027', 'F1-04', date(2026, 11, 26), 96)]
OAGES = [(TODAY - x[6]).days for x in OTH]
assert OAGES == [2, 4, 6, 7, 8, 9, 10, 14] and max(OAGES) < min(AGES)   # 14 days is younger than the 15 day turkey label
assert len(OTH) + len(TK) == 11
DEFAULT_ORDER = [x[0] for x in OTH] + [x[0] for x in TK]                    # newest label first
assert DEFAULT_ORDER[-3:] == ['71452', '71437', '71411'] and DEFAULT_ORDER == sorted(DEFAULT_ORDER, reverse=True)
BYAGE = [x[0] for x in sorted([(o[0], TODAY - o[6]) for o in OTH] + [(t[0], TODAY - t[4]) for t in TK], key=lambda z: -z[1].days)]
assert BYAGE[:3] == ['71411', '71437', '71452']                             # oldest first: 57, 36, 15 days, then the newer labels
