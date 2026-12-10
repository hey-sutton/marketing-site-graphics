"""Every number the four import and export cards show, asserted in Python before a card is built (build.py and the tests
import this module). The cards compute the same numbers in JavaScript from the same data; the tests then read them back
off the screen. All names, items and quantities are invented sample data for Fennick Row Imports (a housewares importer).
One currency ($) on every screen."""
from datetime import date, timedelta
from decimal import Decimal as D

TODAY = date(2026, 12, 10)

# ---- card 1: receive a container against one purchase order (PO5120, receiving ticket RCV5120-1) ----
# lines: SKU, ordered, received (cartons)
PO = [('MG-12W', 180, 180), ('MG-12S', 120, 96), ('BW-6W', 150, 150), ('PL-10W', 140, 0)]
ORDERED = sum(x[1] for x in PO)
RECEIVED = sum(x[2] for x in PO)
assert ORDERED == 590                                 # 180 + 120 + 150 + 140
assert RECEIVED == 426                                # 180 + 96 + 150 + 0
STILL = [x[1] - x[2] for x in PO]
assert STILL == [0, 24, 0, 140] and sum(STILL) == 164  # 0 + 24 + 0 + 140
assert RECEIVED + sum(STILL) == ORDERED               # 426 + 164 = 590
LINE_PCT = [x[2] * 100 // x[1] for x in PO]
assert LINE_PCT == [100, 80, 100, 0]                  # 180/180, 96/120, 150/150, 0/140
RECEIVED_PCT = sum(LINE_PCT) // len(PO)
assert sum(LINE_PCT) == 280 and RECEIVED_PCT == 70    # (100 + 80 + 100 + 0) / 4: the app averages the line percentages
assert round(RECEIVED * 100 / ORDERED) == 72          # a quantity weighted figure would be 72, which is not what the list shows
MG12S_ON_HAND = 38 + 96
assert MG12S_ON_HAND == 134                           # reused on card 2 (Plan by item, On hand)
# receiving list (Purchase orders sub tab, All): PO, vendor, requested delivery, PO status, fulfillment status
LIST = [('PO5133', 'Orvane Enamel Works', '1/25', 'Open', 'Awaiting Shipment'),
        ('PO5129', 'Dovrell Cutlery Works', '1/18', 'Open', 'Awaiting Shipment'),
        ('PO5127', 'Orvane Enamel Works', '1/6', 'Open', 'Shipped'),
        ('PO5120', 'Brightfold Ceramics Co.', '12/9', 'Open', 'Shipped'),
        ('PO5114', 'Orvane Enamel Works', '12/22', 'Open', 'Shipped')]
assert [x[0] for x in LIST] == sorted([x[0] for x in LIST], reverse=True)   # sorted by PO # descending

# ---- card 2: stock on the water (Planning, Plan by time and Plan by item) ----
# weeks: Current (the week of 12/6), then the weeks of 12/13, 12/20, 12/27, 1/3, 1/10
WEEKS = ['Current', '12/13', '12/20', '12/27', '1/3', '1/10']
CP_START = 62
CP_SO = [40, 60, 0, 0, 60, 0]                         # SO2231 ship by 12/11, SO2236 12/16, SO2240 1/5
CP_PO = [0, 0, 120, 0, 100, 0]                        # PO5114 ship by 12/22, PO5127 1/6
assert sum(CP_SO) == 160 == 40 + 60 + 60
assert sum(CP_PO) == 220 == 120 + 100


def grid(start, so, po, plan):
    st, en, cur = [], [], start
    for i in range(6):
        st.append(cur)
        cur = cur - so[i] + max(po[i], plan[i])       # where a planned and a firm PO share a week the grid takes the larger
        en.append(cur)
    return st, en


CP_ST, CP_EN = grid(CP_START, CP_SO, CP_PO, [0] * 6)
assert CP_ST == [62, 22, -38, 82, 82, 122]
assert CP_EN == [22, -38, 82, 82, 122, 122]           # 62-40=22; 22-60=-38; -38+120=82; 82; 82-60+100=122; 122
assert min(CP_EN) == -38 and CP_EN.index(-38) == 1    # the one red cell, week of 12/13
CP_MIN = 40
assert (CP_START + sum(CP_PO)) - (sum(CP_SO) + CP_MIN) == 82   # Net: (62 + 220) - (160 + 40) = 82
CS_START = 20
CS_SO = [0, 0, 40, 0, 0, 0]                           # SO2243 ship by 12/21
CS_PO = [0] * 6
CS_PLAN_QTY, CS_PLAN_WEEK = 60, 4                     # a planned PO of 60 ctn in the week of 1/3
CS_ST, CS_EN = grid(CS_START, CS_SO, CS_PO, [0] * 6)
assert CS_ST == [20, 20, 20, -20, -20, -20] and CS_EN == [20, 20, -20, -20, -20, -20]
plan = [0] * 6
plan[CS_PLAN_WEEK] = CS_PLAN_QTY
CS_ST2, CS_EN2 = grid(CS_START, CS_SO, CS_PO, plan)
assert CS_ST2 == [20, 20, 20, -20, -20, 40]
assert CS_EN2 == [20, 20, -20, -20, 40, 40]           # -20 + 60 = 40: the red cells stop at the week of 1/3
assert [i for i, v in enumerate(CS_EN2) if v < 0] == [2, 3]
# Plan by item: SKU, on hand, open PO, open SO, min stock level
ITEMS = [('CS-3E', 20, 0, 40, 15), ('EB-9B', 48, 0, 24, 24), ('MG-12S', MG12S_ON_HAND, 24, 100, 20),
         ('FP-28E', 90, 80, 70, 30), ('CP-24E', 62, 220, 160, CP_MIN)]


def net(i, p, so, mn):
    return (i + p) - (so + mn)


NET = [net(x[1], x[2], x[3], x[4]) for x in ITEMS]
assert NET == [-35, 0, 38, 70, 82]                    # (20+0)-(40+15), (48+0)-(24+24), (134+24)-(100+20), (90+80)-(70+30), (62+220)-(160+40)
assert NET == sorted(NET)                             # default sort Net ascending
assert ITEMS[0][2] == 0                               # a planned PO on the grid is a plan: CS-3E Open PO stays 0
assert ITEMS[2][2] == STILL[1] == 24                  # MG-12S open on PO5120 after card 1
assert ITEMS[2][1] == MG12S_ON_HAND == 134            # and on hand 38 + 96 after the receipt
CS_PRICE = D('86.40')
assert CS_PRICE * 1 == D('86.40')                     # Buy opens the PO at quantity 1
BUY_QTY = CS_PLAN_QTY
assert BUY_QTY == CS_EN2[CS_PLAN_WEEK] - CS_EN[CS_PLAN_WEEK] == 60
assert BUY_QTY * CS_PRICE == D('5184.00')             # 60 x 86.40

# ---- card 3: reorder around a 75 day lead time (item vendor lead time, a Studio app, Plan by item) ----
LEAD = 75
SAFETY = 15
DAYS_SOLD = 90
# SKU, sold last 90 days, on hand, min stock now, open SO
RT = [('GJ-1L', 270, 118, 140, 64), ('GJ-2L', 135, 84, 70, 30), ('GC-4S', 90, 160, 90, 20)]
PERDAY = [D(x[1]) / DAYS_SOLD for x in RT]
assert PERDAY == [D('3'), D('1.5'), D('1')]           # 270/90, 135/90, 90/90
COVER = [int(D(x[2]) / p) for x, p in zip(RT, PERDAY)]
assert COVER == [39, 56, 160]                         # 118/3 = 39.3 rounded down, 84/1.5, 160/1.0
OFFSET = [c - LEAD for c in COVER]
assert OFFSET == [-36, -19, 85]
ORDER_BY = [TODAY + timedelta(days=o) for o in OFFSET]
assert ORDER_BY == [date(2026, 11, 4), date(2026, 11, 21), date(2027, 3, 5)]
assert [d.strftime('%b') + ' ' + str(d.day) for d in ORDER_BY] == ['Nov 4', 'Nov 21', 'Mar 5']
LATE = [-o if o < 0 else 0 for o in OFFSET]
assert LATE == [36, 19, 0]
SUGG = [int(p * (LEAD + SAFETY)) for p in PERDAY]
assert SUGG == [270, 135, 90]                         # per day x (75 + 15)
assert [x[3] for x in RT] == [140, 70, 90]
CHANGED = [i for i, x in enumerate(RT) if SUGG[i] != x[3]]
assert CHANGED == [0, 1]                              # GC-4S is already at 90 and is left out
NET3 = [net(x[2], 0, x[4], s) for x, s in zip(RT, SUGG)]
assert NET3 == [-216, -81, 50]                        # (118+0)-(64+270), (84+0)-(30+135), (160+0)-(20+90)
assert NET3 == sorted(NET3)

# ---- card 4: landed cost per carton for the PO5120 container (a Studio app, Inventory Serialized) ----
# lots received from PO5120: inventory #, SKU, bin, qty, cost per carton
LOTS = [('61201', 'MG-12W', 'R-02-1', 180, D('38.00')), ('61202', 'MG-12S', 'R-02-2', 96, D('41.60')),
        ('61203', 'BW-6W', 'R-04-1', 150, D('24.00'))]
assert [x[3] for x in LOTS] == [x[2] for x in PO[:3]]  # the same 180, 96 and 150 received on card 1
VALUE = [x[3] * x[4] for x in LOTS]
assert VALUE == [D('6840.00'), D('3993.60'), D('3600.00')]
TOTAL_VALUE = sum(VALUE)
assert TOTAL_VALUE == D('14433.60')                   # 6,840.00 + 3,993.60 + 3,600.00
CHARGES = [('Ocean freight', D('2410.00')), ('Duty', D('888.40')), ('Port and drayage', D('310.00'))]
CHARGE_TOTAL = sum(c[1] for c in CHARGES)
assert CHARGE_TOTAL == D('3608.40')                   # 2,410.00 + 888.40 + 310.00
SHARE = [CHARGE_TOTAL * v / TOTAL_VALUE for v in VALUE]
assert SHARE == [D('1710.00'), D('998.40'), D('900.00')]   # spread by value
assert sum(SHARE) == CHARGE_TOTAL
ADD = [s / x[3] for s, x in zip(SHARE, LOTS)]
assert ADD == [D('9.50'), D('10.40'), D('6.00')]      # 1,710.00/180, 998.40/96, 900.00/150
LANDED = [x[4] + a for x, a in zip(LOTS, ADD)]
assert LANDED == [D('47.50'), D('52.00'), D('30.00')]
NEW_VALUE = [x[3] * l for x, l in zip(LOTS, LANDED)]
assert NEW_VALUE == [D('8550.00'), D('4992.00'), D('4500.00')]
NEW_TOTAL = sum(NEW_VALUE)
assert NEW_TOTAL == D('18042.00') == TOTAL_VALUE + CHARGE_TOTAL   # 14,433.60 + 3,608.40
# other lots on the same Serialized list (older receipts, not part of the container): inventory #, SKU, bin, vendor, qty, cost per carton
OTHER = [('61197', 'CS-3E', 'R-01-6', 'Orvane Enamel Works', 20, D('86.40')), ('61195', 'MG-12S', 'R-02-2', 'Brightfold Ceramics Co.', 38, D('41.60')),
         ('61193', 'FP-28E', 'R-01-5', 'Orvane Enamel Works', 90, D('44.00')), ('61190', 'EB-9B', 'R-01-4', 'Orvane Enamel Works', 48, D('31.50')),
         ('61188', 'CP-24E', 'R-01-2', 'Orvane Enamel Works', 62, D('58.00')),
         ('61184', 'BW-6W', 'R-04-2', 'Brightfold Ceramics Co.', 60, D('22.00')), ('61181', 'MG-12W', 'R-02-1', 'Brightfold Ceramics Co.', 40, D('36.00'))]
OTHER_VALUE = [x[4] * x[5] for x in OTHER]
assert OTHER_VALUE == [D('1728.00'), D('1580.80'), D('3960.00'), D('1512.00'), D('3596.00'), D('1320.00'), D('1440.00')]
assert OTHER[1][4] + LOTS[1][3] == MG12S_ON_HAND == 134   # MG-12S: the 38 already on hand plus the 96 received on card 1
assert [x[4] for x in OTHER if x[1] in ('CS-3E', 'EB-9B', 'FP-28E', 'CP-24E')] == [20, 90, 48, 62]   # the on hand figures on card 2
assert OTHER[0][5] == CS_PRICE                        # CS-3E at the vendor price used on card 2
assert LOTS[0][3] + LOTS[1][3] + LOTS[2][3] == RECEIVED == 426
