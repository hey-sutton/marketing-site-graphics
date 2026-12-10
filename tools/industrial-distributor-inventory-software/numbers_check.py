"""Every number the four industrial supply distributor cards show, asserted in Python before a card is built (build.py and
the tests import this module). The cards compute the same numbers in JavaScript from the same data; the tests then read
them back off the screen. All names, items and quantities are invented sample data for Halvern Industrial Supply."""
from decimal import Decimal as D

# ---- card 1: sell by the customer's number, ship from the one item you stock (SO-30418, Cedar Ridge Mills) ----
# alias items: alias SKU, name, fulfillment item
ALIASES = [('CRM-6205', 'Bearing 6205 2RS', 'BRG-6205-2RS'), ('6205-2RSH', 'Bearing 6205 2RSH', 'BRG-6205-2RS'), ('CRM-B52', 'V-belt B52', 'BLT-B52')]
MORE = [('CRM-6309', 'BRG-6309-2RS'), ('MLR-HC12', 'HC-12SS'), ('CRM-A48', 'BLT-A48'), ('GRS-EP2', 'GR-EP2'), ('PB-204X', 'PB-204'), ('CRM-6312', 'BRG-6312-2RS'), ('MLR-A52', 'BLT-A52'), ('PB-205X', 'PB-205')]
assert len(ALIASES) + len(MORE) == 11                                  # the list says 11 aliases; 10 distinct stocked items
assert len({a[2] for a in ALIASES} | {m[1] for m in MORE}) == 10
assert sum(1 for a in ALIASES if a[2] == 'BRG-6205-2RS') == 2          # Item aliases (2) on BRG-6205-2RS
BINS_BRG = [('A-12', 120), ('A-13', 90)]
BINS_BLT = [('D-03', 40)]
ON_HAND_BRG = sum(b[1] for b in BINS_BRG)
assert ON_HAND_BRG == 210                                              # 120 + 90
ON_HAND_BLT = sum(b[1] for b in BINS_BLT)
assert ON_HAND_BLT == 40                                               # D-03 40
SO1 = [('CRM-6205', 'Bearing 6205 2RS', 60, D('7.40')), ('CRM-B52', 'V-belt B52', 12, D('18.90'))]
AMT1 = [q * p for _, _, q, p in SO1]
assert AMT1 == [D('444.00'), D('226.80')]                              # 60 x 7.40, 12 x 18.90
TOTAL1 = sum(AMT1)
assert TOTAL1 == D('670.80')                                           # 444.00 + 226.80
UNITS1 = sum(x[2] for x in SO1)
assert UNITS1 == 72                                                    # 60 + 12
assert SO1[0][2] <= ON_HAND_BRG and SO1[1][2] <= ON_HAND_BLT           # 60 <= 210 and 12 <= 40: both lines Fully available
PICK1 = [('BRG-6205-2RS', 60, 'A-12'), ('BLT-B52', 12, 'D-03')]
assert PICK1[0][1] <= BINS_BRG[0][1]                                   # A-12 holds 120, the 60 come from there
assert sum(p[1] for p in PICK1) == UNITS1 == 72                        # 60 + 12 = 72 units picked, nothing left

# ---- card 2: assemble to order, hose assembly HA-06-24 (SO-30377, MO-2241) ----
ASSY_QTY = 8
BOM = [('HSE-06', 'Hose, 3/8 in', 'ft', 2, D('3.60'), 180), ('FT-06J', 'Fitting, JIC female', 'ea', 2, D('4.15'), 96), ('CS-06', 'Crimp sleeve', 'ea', 2, D('1.05'), 52)]
UNIT_COST = sum(per * c for _, _, _, per, c, _ in BOM)
assert UNIT_COST == D('17.60')                                         # 7.20 + 8.30 + 2.10
NEED = [per * ASSY_QTY for _, _, _, per, _, _ in BOM]
assert NEED == [16, 16, 16]                                            # 2 x 8 each
MATL = [n * c for n, (_, _, _, _, c, _) in zip(NEED, BOM)]
assert MATL == [D('57.60'), D('66.40'), D('16.80')]
assert sum(MATL) == D('140.80') == ASSY_QTY * UNIT_COST                # 57.60 + 66.40 + 16.80 = 8 x 17.60
LINE_PRICE = D('34.50')
assert ASSY_QTY * LINE_PRICE == D('276.00')                            # order line 8 x 34.50
assert all(b[5] >= n for b, n in zip(BOM, NEED))                       # 180 >= 16, 96 >= 16, 52 >= 16: each shows "N of 16"
HOSE_LABELS = [('10441', 11), ('10518', 169)]
assert sum(l[1] for l in HOSE_LABELS) == 180 == BOM[0][5]              # 11 + 169
PICK_HOSE = [('10441', 11), ('10518', NEED[0] - 11)]
assert PICK_HOSE[1][1] == 5 and sum(p[1] for p in PICK_HOSE) == 16     # oldest label first: 11 + 5 = 16 ft
AFTER = [HOSE_LABELS[0][1] - PICK_HOSE[0][1], HOSE_LABELS[1][1] - PICK_HOSE[1][1]]
assert AFTER == [0, 164] and sum(AFTER) == 164 == BOM[0][5] - NEED[0]  # 0 + 164 = 180 - 16
ON_AFTER = [b[5] - n for b, n in zip(BOM, NEED)]
assert ON_AFTER == [164, 80, 36]                                       # fittings 96 - 16, crimp sleeves 52 - 16

# ---- card 3: quantity price breaks on a quote that carry to the sales order (QT-3318 to SO-30431) ----
BRK = [(100, D('38.00')), (500, D('160.00')), (2000, D('520.00'))]     # quantity, total for that quantity
BRK_UNIT = [t / q for q, t in BRK]
assert BRK_UNIT == [D('0.38'), D('0.32'), D('0.26')]                   # 38.00 / 100, 160.00 / 500, 520.00 / 2,000
HCS_DEFAULT, WSH_QTY, WSH_PRICE = D('0.42'), 2000, D('0.05')
WSH_AMT = WSH_QTY * WSH_PRICE
assert WSH_AMT == D('100.00')                                          # 2,000 x 0.05
assert 100 * HCS_DEFAULT == D('42.00') and 100 * HCS_DEFAULT + WSH_AMT == D('142.00')
def break_unit(q):
    """highest break whose quantity is at or below the line quantity (the app's getApplicablePriceBreak)"""
    ok = [(bq, bt / bq) for bq, bt in BRK if bq <= q]
    return ok[-1][1]
Q3 = [100, 1200, 2000]
U3 = [break_unit(q) for q in Q3]
assert U3 == [D('0.38'), D('0.32'), D('0.26')]
L3 = [q * u for q, u in zip(Q3, U3)]
assert L3 == [D('38.00'), D('384.00'), D('520.00')]                    # 100 x 0.38, 1,200 x 0.32, 2,000 x 0.26
T3 = [l + WSH_AMT for l in L3]
assert T3 == [D('138.00'), D('484.00'), D('620.00')]                   # 38 + 100, 384 + 100, 520 + 100
UNITS3 = Q3[2] + WSH_QTY
assert UNITS3 == 4000                                                  # 2,000 + 2,000
assert T3[2] == L3[2] + WSH_AMT == D('620.00')                         # the order total equals the quote total

# ---- card 4: paste a repair list, then a purchase order (SO-30452 to PO-1043) ----
# SKU, qty, name, sell price, vendor price
R4 = [('BRG-6309-2RS', 4, 'Ball bearing 6309, 2RS', D('21.50'), D('14.20')), ('SEAL-TC-45', 8, 'Oil seal TC 45 mm', D('3.20'), D('1.85')),
      ('GSK-GB120', 2, 'Gearbox gasket GB120', D('9.75'), D('5.60')), ('KEY-12X8X70', 3, 'Key stock 12 x 8 x 70 mm', D('4.10'), D('2.40')),
      ('CPL-L100-SPD', 2, 'Coupling L100, spider', D('14.90'), D('9.10'))]
SELL = [q * p for _, q, _, p, _ in R4]
assert SELL == [D('86.00'), D('25.60'), D('19.50'), D('12.30'), D('29.80')]
TOTAL4 = sum(SELL)
assert TOTAL4 == D('173.20')                                           # 86.00 + 25.60 + 19.50 + 12.30 + 29.80
UNITS4 = sum(x[1] for x in R4)
assert UNITS4 == 19                                                    # 4 + 8 + 2 + 3 + 2
assert 5 + 1 == 6                                                      # six pasted rows: 5 matched + 1 unmatched
BUY = [q * v for _, q, _, _, v in R4]
assert BUY == [D('56.80'), D('14.80'), D('11.20'), D('7.20'), D('18.20')]
PO_TOTAL = sum(BUY)
assert PO_TOTAL == D('108.20')                                         # 56.80 + 14.80 + 11.20 + 7.20 + 18.20
assert sum(x[1] for x in R4) == UNITS4                                 # PO quantities equal the order quantities: 19 units on both
