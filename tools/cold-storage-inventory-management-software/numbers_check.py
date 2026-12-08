"""Every number the four cold storage cards show, asserted in Python before a card is built (build.py and the tests
import this module). The cards compute the same numbers in JavaScript from the same data; the tests then read them back
off the screen. All names, items, lots and quantities are invented sample data for Pellow Creek Cold Storage."""

# ---- card 1: receive and put away by lot and expiry (PO-4417) ----
# PO lines: SKU, cases ordered, on hand before
PO = [('BB-10', 240, 312), ('GP-20', 180, 96), ('DM-10', 120, 0)]
ORDERED = sum(x[1] for x in PO)
assert ORDERED == 540                                 # 240 + 180 + 120
# lots from the case labels: lot, SKU, cases, expires, bin, label. BB-10 came in as two lots
LOTS = [('TR-2611A', 'BB-10', 160, 'Nov 9, 2028', 'F1-03', 'LB-70311'),
        ('TR-2610C', 'BB-10', 80, 'Oct 20, 2028', 'F1-04', 'LB-70312'),
        ('TR-2611F', 'GP-20', 180, 'Nov 2, 2028', 'F1-07', 'LB-70313'),
        ('TR-2609K', 'DM-10', 120, 'Sep 14, 2028', 'F2-02', 'LB-70314')]
assert len(LOTS) == 4
assert sum(l[2] for l in LOTS if l[1] == 'BB-10') == 240     # 160 + 80
for sku, q, _ in PO:
    assert sum(l[2] for l in LOTS if l[1] == sku) == q
assert sum(l[2] for l in LOTS) == ORDERED == 540      # 160 + 80 + 180 + 120
assert len({l[4] for l in LOTS}) == 4                 # one lot per bin
ON_HAND_AFTER = [b + q for _, q, b in PO]
assert ON_HAND_AFTER == [552, 276, 120]               # 312 + 240, 96 + 180, 0 + 120
# open POs on the Receiving list: PO, vendor, expected, lines, cases
OPEN_POS = [('PO-4409', 'Corvale Seafood', 'Dec 5', 2, 210), ('PO-4417', 'Tamsin Ridge Farms', 'Dec 8', 3, ORDERED),
            ('PO-4421', 'Oakmere Poultry', 'Dec 10', 4, 360)]
assert sum(p[4] for p in OPEN_POS) == 1110            # 210 + 540 + 360

# ---- card 2: count a freezer bin (F3-04) ----
# labels in the bin: label, SKU, lot, system, counted
BIN = [('LB-68120', 'CT-40', 'OP-1022', 48, 45), ('LB-68207', 'SH-12', 'CV-0930', 64, 64),
       ('LB-68311', 'FF-30', 'HM-1015', 30, 32)]
SYSTEM = sum(b[3] for b in BIN)
COUNTED = sum(b[4] for b in BIN)
VAR = [b[4] - b[3] for b in BIN]
assert SYSTEM == 142                                  # 48 + 64 + 30
assert COUNTED == 141                                 # 45 + 64 + 32
assert VAR == [-3, 0, 2] and sum(VAR) == -1 == COUNTED - SYSTEM
ADJ = [v for v in VAR if v]
assert len(ADJ) == 2                                  # Apply (2)
ITEM_ON_HAND = {'CT-40': 388, 'FF-30': 210}
assert ITEM_ON_HAND['CT-40'] + VAR[0] == 385 and ITEM_ON_HAND['FF-30'] + VAR[2] == 212
# ledger: date, bin, SKU, change, reason (newest first; the first two are this count)
LEDGER = [('Dec 8', 'F3-04', 'CT-40', -3, 'Cycle Count'), ('Dec 8', 'F3-04', 'FF-30', 2, 'Cycle Count'),
          ('Dec 7', 'F3-02', 'SH-12', 1, 'Cycle Count'), ('Dec 6', 'F3-01', 'CT-40', -2, 'Damaged')]
assert [l[3] for l in LEDGER[:2]] == ADJ

# ---- card 3: hold and release a lot (OP-1108) ----
HOLD = [('LB-69402', 'F3-06', 56), ('LB-69403', 'F3-07', 56), ('LB-69404', 'F4-01', 40)]
HOLD_CS = sum(h[2] for h in HOLD)
assert HOLD_CS == 152                                 # 56 + 56 + 40
OTHER = ('CV-1117', 'SH-12', 36, 'Dec 3')             # held since Dec 3, released in step 5
assert HOLD_CS + OTHER[2] == 188                      # Quarantined tab: 2 lots, 152 + 36
assert 188 - OTHER[2] == HOLD_CS                      # after the release: 1 lot, 152

# ---- card 4: pick oldest first and ship pallets (SO-5531) ----
SO = [('CT-40', 60), ('BB-10', 50), ('GP-20', 40)]
SO_CS = sum(x[1] for x in SO)
assert SO_CS == 150                                   # 60 + 50 + 40
# CT-40 lots by received date, oldest first: lot, received, bin, cases in the bin
CT_LOTS = [('OP-0917', 'Sep 17', 'F3-02', 22), ('OP-1022', 'Oct 22', 'F3-04', 45)]
assert CT_LOTS[1][3] == BIN[0][4]                     # OP-1022 holds the 45 counted in card 2
need, takes = SO[0][1], []
for lot in CT_LOTS:                                   # FIFO: empty the oldest lot first
    t = min(need, lot[3]); takes.append(t); need -= t
assert takes == [22, 38] and need == 0                # 22 + 38 = 60
assert CT_LOTS[1][3] - takes[1] == 7                  # 45 take 38, 7 left
# picks: SKU, lot, bin, label, cases
PICKS = [('CT-40', 'OP-0917', 'F3-02', 'LB-66410', 22), ('CT-40', 'OP-1022', 'F3-04', 'LB-68120', 38),
         ('BB-10', 'TR-2608B', 'F1-01', 'LB-65902', 50), ('GP-20', 'TR-2609D', 'F1-06', 'LB-67133', 40)]
assert len(PICKS) == 4 and sum(p[4] for p in PICKS) == SO_CS          # 22 + 38 + 50 + 40 = 150
for sku, q in SO:
    assert sum(p[4] for p in PICKS if p[0] == sku) == q
PALLETS = [('PLT-1', [('CT-40', 60)]), ('PLT-2', [('BB-10', 50), ('GP-20', 40)])]
PAL_CS = [sum(q for _, q in p[1]) for p in PALLETS]
assert PAL_CS == [60, 90] and sum(PAL_CS) == SO_CS    # 60 + 90 = 150
