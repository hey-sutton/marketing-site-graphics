"""Every number the four 3PL cards show, asserted in Python before a card is built (build.py and the tests import this
module, so a wrong number stops the build). The cards compute the same numbers in JavaScript from the same constants;
the tests then read them off the screen. All names, labels and quantities are invented sample data for Kestrel Point
Fulfillment."""
from decimal import Decimal as D

# ---- card 1: keep each client's stock in its own bins, and move a pallet into a client's bin ----
# bin contents of ALD-A01: (item, label, lot, qty ea)
ALD = [('Green tea tin 50 g', '71204', 'GT-2411', 240), ('Chai blend 200 g', '71209', 'CB-2410', 180), ('Tea sampler box', '71215', 'SB-2411', 96)]
assert len(ALD) == 3
ALD_BEFORE = sum(x[3] for x in ALD)
assert ALD_BEFORE == 516                              # 240 + 180 + 96 units on 3 labels (not shown, the card ends on the alert)
MOVE = ('Chai blend 200 g', '71388', 'CB-2411', 120)  # the pallet on the dock, moved by label
DOCK = [('71388', 'Chai blend 200 g', 120), ('71392', 'Ceramic mug 12 oz', 90)]
assert DOCK[0][2] == MOVE[3] == 120 and len(DOCK) == 2
assert sum(x[2] for x in DOCK) == 210                 # 120 + 90 on the dock before
assert sum(x[2] for x in DOCK[1:]) == 90 and len(DOCK[1:]) == 1   # dock after: 90 ea on 1 label
assert ALD_BEFORE + MOVE[3] == 636 and len(ALD) + 1 == 4          # ALD-A01 after: 636 units on 4 labels (not shown)
BINS = [('ALD-A01', 3), ('ALD-A02', 2), ('TDW-B01', 2), ('BRM-C01', 4), ('DOCK-01', 2), ('ALD-A03', 1), ('TDW-B02', 2), ('TDW-B03', 1),
        ('BRM-C02', 3), ('BRM-C03', 2), ('QC-01', 1), ('DOCK-02', 1), ('PACK-01', 2),
        ('ALD-A04', 2), ('QC-02', 1), ('PACK-02', 1)]   # the Items column: + N (the first five are the bins the walkthrough uses)
assert BINS[0][1] == len(ALD) == 3 and BINS[4][1] == len(DOCK) == 2 and len(BINS) == 16

# ---- card 2: receive a client's delivery into the client's bin and see what is still short (PO-4471) ----
# lines: SKU, expected, counted at the dock
PO = [('TDW-MG-12', 480, 456), ('TDW-MG-16', 240, 240), ('TDW-GB-02', 120, 120)]
EXPECTED = sum(x[1] for x in PO)
RECEIVED = sum(x[2] for x in PO)
assert EXPECTED == 840                                # 480 + 240 + 120
assert RECEIVED == 816                                # 456 + 240 + 120
STILL_DUE = EXPECTED - RECEIVED
assert STILL_DUE == 24 and PO[0][1] - PO[0][2] == 24  # 840 - 816 = 24, all on the mug 12 oz line
assert PO[1][1] - PO[1][2] == 0 and PO[2][1] - PO[2][2] == 0

# ---- card 3: pick a client's order from its bin, pack it on a pallet and ship it (SO-9150) ----
SO_QTY, AVAIL, PICK = 96, 150, 96
assert min(AVAIL, SO_QTY) == PICK                     # the pick quantity preloads to the smaller of available and left to pick
assert AVAIL - PICK == 54                             # left in BRM-C01 (not shown)
PICKED = PACKED = SHIPPED = PICK
assert SO_QTY == PICKED == PACKED == SHIPPED == 96    # order = picked = packed = shipped, on 1 pallet
PALLETS = 1

# ---- card 4: month end client billing ----
# price list Alder Finch rates: discount 10 percent on four service items, in cents
DISC_PCT = 10
RATES = [('Storage per pallet position day', 50), ('Receiving per pallet', 1000), ('Order line handling', 40), ('Outbound pallet', 500)]
UPD = [r * (100 - DISC_PCT) // 100 for _, r in RATES]
assert [r * (100 - DISC_PCT) % 100 for _, r in RATES] == [0, 0, 0, 0]   # every updated price is exact in cents
assert UPD == [45, 900, 36, 450]                      # 0.50 x 0.90 = 0.45; 10.00 x 0.90 = 9.00; 0.40 x 0.90 = 0.36; 5.00 x 0.90 = 4.50
# November counts per client: positions, receiving pallets, order lines, outbound pallets, status
DAYS = 30
CLIENTS = [('Alder Finch Tea', 18, 14, 620, 22, 'Ready'), ('Tidewell Goods', 12, 9, 410, 15, 'Ready'), ('Bramblewick Pet Supply', 26, 20, 1150, 31, 'Needs Review')]
POSDAYS = [c[1] * DAYS for c in CLIENTS]
assert POSDAYS == [540, 360, 780]                     # 18 x 30, 12 x 30, 26 x 30
assert [c[2] for c in CLIENTS] == [14, 9, 20] and [c[3] for c in CLIENTS] == [620, 410, 1150] and [c[4] for c in CLIENTS] == [22, 15, 31]
READY = sum(1 for c in CLIENTS if c[5] == 'Ready')
assert READY == 2                                     # the Create billing orders (2) count: Alder Finch Tea + Tidewell Goods
ORDERS = ['SO-9240', 'SO-9241']
assert len(ORDERS) == READY
# SO-9240, Alder Finch Tea: quantity x updated price, in cents
Q = [POSDAYS[0], CLIENTS[0][2], CLIENTS[0][3], CLIENTS[0][4]]
assert Q == [540, 14, 620, 22]
LINES = [q * u for q, u in zip(Q, UPD)]
assert LINES == [24300, 12600, 22320, 9900]           # 540 x 0.45 = 243.00; 14 x 9.00 = 126.00; 620 x 0.36 = 223.20; 22 x 4.50 = 99.00
TOTAL = sum(LINES)
assert TOTAL == 69120                                 # 243.00 + 126.00 + 223.20 + 99.00 = 691.20
assert D(TOTAL) / 100 == D('691.20')
# price lists screen: (name, item count, customer count); the first three are the clients' lists
PRICE_LISTS = [('Alder Finch rates', 4, 1), ('Tidewell rates', 4, 1), ('Bramblewick rates', 4, 1), ('Default rates', 4, 0), ('Pick and pack rates', 6, 0),
               ('Pallet only rates', 3, 0), ('Kitting rates', 5, 0), ('Overflow rates', 3, 0), ('Peak season rates', 4, 0), ('Pilot client rates', 4, 0),
               ('Spring promo rates', 4, 0), ('Legacy rates', 2, 0), ('Storage only rates', 3, 0), ('Handling only rates', 3, 0), ('Trial rates', 4, 0), ('Weekend rates', 4, 0)]
assert len(PRICE_LISTS) == 16
assert all(p[1] == len(RATES) == 4 and p[2] == 1 for p in PRICE_LISTS[:3])   # one customer each, four service items each
