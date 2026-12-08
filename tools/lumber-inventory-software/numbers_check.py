"""Every number the lumber distributor cards show, asserted in Python before a card is built (build.py and the tests
import this module). The cards compute the same numbers in JavaScript from the same data; the tests then read them
back off the screen. All names, items and quantities are invented sample data for Tamarack Flats Lumber.
Units: card 1 is in pcs only. Card 2 uses each item's stock unit (pcs or ea). Nothing converts between units."""
from decimal import Decimal as D

# ---- card 1: receive a mill shipment bundle by bundle (PO-5530) ----
# PO lines: SKU, ordered pcs, pcs per bundle, on hand before
PO = [('DL-2408', 832, 208, 312), ('DL-2616', 384, 128, 96)]
ORDERED = sum(x[1] for x in PO)
assert ORDERED == 1216                                   # 832 + 384
assert PO[0][1] == 4 * PO[0][2] and PO[1][1] == 3 * PO[1][2]   # 4 x 208 and 3 x 128
# the bundles on the truck, in receiving order: mill tag (the lot), SKU, pcs, bin, the label Sutton assigns
BUNDLES = [('OB-71842', 'DL-2408', 208, 'Bay A3', 'LB-40211'), ('OB-71843', 'DL-2408', 208, 'Bay A3', 'LB-40212'),
           ('OB-71844', 'DL-2408', 208, 'Bay A4', 'LB-40213'), ('OB-71845', 'DL-2408', 208, 'Bay A4', 'LB-40214'),
           ('OB-71901', 'DL-2616', 128, 'Bay C1', 'LB-40215'), ('OB-71902', 'DL-2616', 128, 'Bay C1', 'LB-40216')]
assert len(BUNDLES) == 6 and len({b[0] for b in BUNDLES}) == 6 and len({b[4] for b in BUNDLES}) == 6
ON_TRUCK = sum(b[2] for b in BUNDLES)
assert ON_TRUCK == 1088                                  # 208 + 208 + 208 + 208 + 128 + 128
FIRST = BUNDLES[0][2]
assert FIRST == 208
assert PO[0][3] + FIRST == 520                           # DL-2408 on hand 312 + 208
REST = BUNDLES[1:]
assert len(REST) == 5
REST_2408 = sum(b[2] for b in REST if b[1] == 'DL-2408')
REST_2616 = sum(b[2] for b in REST if b[1] == 'DL-2616')
assert REST_2408 == 624 and REST_2616 == 256 and REST_2408 + REST_2616 == 880   # 624 + 256 = 880
assert FIRST + 880 == ON_TRUCK                           # 208 + 880 = 1,088
RCV = {sku: sum(b[2] for b in BUNDLES if b[1] == sku) for sku, *_ in PO}
assert RCV == {'DL-2408': 832, 'DL-2616': 256}           # 832 of 832, 256 of 384
OPEN = ORDERED - ON_TRUCK
assert OPEN == 128 == PO[1][1] - RCV['DL-2616'] == PO[1][2]   # one DL-2616 bundle did not ship
ON_HAND = {sku: oh + RCV[sku] for sku, _, _, oh in PO}
assert ON_HAND == {'DL-2408': 1144, 'DL-2616': 352}      # 312 + 832, 96 + 256
# stock already in the yard before the truck, oldest first: label, lot, SKU, pcs, bin, received
EXISTING = [('LB-39977', 'OB-70511', 'DL-2408', 104, 'Bay A3', 'Nov 21'), ('LB-39981', 'OB-70512', 'DL-2408', 208, 'Bay A4', 'Nov 21'),
            ('LB-39990', 'OB-70620', 'DL-2616', 96, 'Bay C1', 'Nov 24')]
for sku, _, _, oh in PO:
    assert sum(e[3] for e in EXISTING if e[2] == sku) == oh    # 104 + 208 = 312, 96
BAYS = sorted({b[3] for b in BUNDLES})
assert BAYS == ['Bay A3', 'Bay A4', 'Bay C1']

# ---- card 2: contractor and trade price lists (Framing Contractors, Q-3318, SO-21470) ----
DISC = D('0.12')                                         # the list: 12% off the default sales price
# items on the list: SKU, default sales price, override (set price) or None
ITEMS = [('DL-2408', D('4.79'), D('3.95')), ('DL-2616', D('14.50'), None), ('DL-21012', D('19.00'), None),
         ('PW-4812', D('42.00'), D('36.50')), ('JH-210', D('2.25'), None)]


def list_price(default, override):
    return override if override is not None else (default * (1 - DISC)).quantize(D('0.01'))


PRICE = {s: list_price(d, o) for s, d, o in ITEMS}
DEFAULT = {s: d for s, d, _ in ITEMS}
assert PRICE == {'DL-2408': D('3.95'), 'DL-2616': D('12.76'), 'DL-21012': D('16.72'), 'PW-4812': D('36.50'), 'JH-210': D('1.98')}
for s, d, o in ITEMS:                                    # the 12% prices are exact, no rounding hidden on screen
    if o is None:
        assert d * (1 - DISC) == PRICE[s]
assert sum(1 for _, _, o in ITEMS if o is not None) == 2
CUSTOMERS = ['Larkspur Framing Co', 'Bramble Creek Homes', 'Northgate Framing', 'Hollis Grant Builders']
assert len(CUSTOMERS) == 4
# quote Q-3318 for Larkspur Framing Co: SKU, qty, unit
QUOTE = [('DL-2408', 240, 'pcs'), ('DL-2616', 64, 'pcs'), ('PW-4812', 40, 'pcs'), ('JH-210', 120, 'ea')]
AMT = [q * PRICE[s] for s, q, _ in QUOTE]
assert AMT == [D('948.00'), D('816.64'), D('1460.00'), D('237.60')]
TOTAL = sum(AMT)
assert TOTAL == D('3462.24')                             # 948.00 + 816.64 + 1,460.00 + 237.60
DAMT = [q * DEFAULT[s] for s, q, _ in QUOTE]
assert DAMT == [D('1149.60'), D('928.00'), D('1680.00'), D('270.00')]
DTOTAL = sum(DAMT)
assert DTOTAL == D('4027.60')                            # 1,149.60 + 928.00 + 1,680.00 + 270.00
SAVED = DTOTAL - TOTAL
assert SAVED == D('565.36')
QTY = sum(q for _, q, _ in QUOTE)
assert QTY == 464                                        # 240 + 64 + 40 + 120
# stock on the sales order: PW-4812 needs 40, 28 available, so it is Short
PW_AVAIL = 28
assert PW_AVAIL < QUOTE[2][1] and QUOTE[2][1] - PW_AVAIL == 12
# card 1 and card 2 agree on stock: after the receipt DL-2408 has 1,144 on hand and DL-2616 352, both cover the quote
assert ON_HAND['DL-2408'] >= QUOTE[0][1] and ON_HAND['DL-2616'] >= QUOTE[1][1]
# the other price lists on the start screen: name, % off default, customers
LISTS = [('Framing Contractors', 12, len(CUSTOMERS)), ('Remodelers', 6, 9), ('Deck Builders', 8, 3)]
assert sum(x[2] for x in LISTS) == 16 and len(LISTS) == 3   # 4 + 9 + 3 customers on 3 lists

# ---- card 3: buy in board feet, receive as pieces (PO-5541). Purchase side only: the vendor item's purchase UoM (bf)
# converts to the stock UoM (pcs) at receiving. Nothing on the sales side. ----
BF_PER_PC = {'DL-2616': 16, 'DL-2812': 16}               # 2 x 6 x 16 / 12 = 16; 2 x 8 x 12 / 12 = 16
assert 2 * 6 * 16 // 12 == 16 and 2 * 8 * 12 // 12 == 16 and (2 * 6 * 16) % 12 == 0 and (2 * 8 * 12) % 12 == 0
# PO lines: SKU, bf ordered, price per bf, on hand before (pcs)
PO3 = [('DL-2616', 4096, D('0.88'), ON_HAND['DL-2616']), ('DL-2812', 3072, D('0.94'), 64)]
PO3_AMT = [bf * p for _, bf, p, _ in PO3]
assert PO3_AMT == [D('3604.48'), D('2887.68')]
PO3_TOTAL = sum(PO3_AMT)
assert PO3_TOTAL == D('6492.16')                         # 3,604.48 + 2,887.68
PO3_BF = sum(x[1] for x in PO3)
assert PO3_BF == 7168                                    # 4,096 + 3,072
PO3_PCS = {s: bf // BF_PER_PC[s] for s, bf, _, _ in PO3}
assert all(bf % BF_PER_PC[s] == 0 for s, bf, _, _ in PO3)
assert PO3_PCS == {'DL-2616': 256, 'DL-2812': 192} and sum(PO3_PCS.values()) == 448
# bundles: tag (lot), SKU, bf, pcs, bin, label
B3 = [('OB-72210', 'DL-2616', 2048, 128, 'Bay C1', 'LB-40231'), ('OB-72211', 'DL-2616', 2048, 128, 'Bay C1', 'LB-40232'),
      ('OB-72230', 'DL-2812', 1536, 96, 'Bay C2', 'LB-40233'), ('OB-72231', 'DL-2812', 1536, 96, 'Bay C2', 'LB-40234')]
for t, s, bf, pc, _, _ in B3:
    assert bf == pc * BF_PER_PC[s]                       # 2,048 bf = 128 pcs, 1,536 bf = 96 pcs
assert sum(b[2] for b in B3) == PO3_BF and sum(b[3] for b in B3) == 448
COST_PC = {s: p * BF_PER_PC[s] for s, _, p, _ in PO3}    # cost per stock unit = PO price per bf x conversion
assert COST_PC == {'DL-2616': D('14.08'), 'DL-2812': D('15.04')}
assert COST_PC['DL-2616'] * 256 + COST_PC['DL-2812'] * 192 == PO3_TOTAL   # the receipt carries the whole PO value
OH3 = {s: oh + PO3_PCS[s] for s, _, _, oh in PO3}
assert OH3 == {'DL-2616': 608, 'DL-2812': 256}           # 352 + 256, 64 + 192
# DL-2616 labels on the item screen, oldest first: card 1's three plus the two new ones
DL2616_LABELS = [('LB-39990', 96, 'Nov 24'), ('LB-40215', 128, 'Dec 8'), ('LB-40216', 128, 'Dec 8'), ('LB-40231', 128, 'Dec 10'), ('LB-40232', 128, 'Dec 10')]
assert sum(x[1] for x in DL2616_LABELS) == OH3['DL-2616']

# ---- card 4: a deck package made from yard stock (SO-21488, MO-3307). Core: a Make and Sell item with a BOM, an MO that
# picks components from labels oldest first, and output booked as a new label. No cutting. ----
PKG_QTY = 2
# BOM per package: SKU, qty, unit, standard cost
BOM4 = [('DL-2616', 13, 'pcs', D('9.80')), ('DL-21012', 4, 'pcs', D('13.25')), ('DB-5612', 34, 'pcs', D('11.40')),
        ('JH-26', 26, 'ea', D('0.95')), ('SC-3', 4, 'ea', D('21.50'))]
LINE4 = [q * c for _, q, _, c in BOM4]
assert LINE4 == [D('127.40'), D('53.00'), D('387.60'), D('24.70'), D('86.00')]
ROLLED = sum(LINE4)
assert ROLLED == D('678.70')                             # 127.40 + 53.00 + 387.60 + 24.70 + 86.00
assert ROLLED * PKG_QTY == D('1357.40')
NEED4 = {s: q * PKG_QTY for s, q, _, _ in BOM4}
assert NEED4 == {'DL-2616': 26, 'DL-21012': 8, 'DB-5612': 68, 'JH-26': 52, 'SC-3': 8}
# picks, oldest label first: label, SKU, qty picked, label qty, bin, received
PICKS4 = [('LB-39990', 'DL-2616', 26, 96, 'Bay C1', 'Nov 24'), ('LB-40102', 'DL-21012', 8, 48, 'Bay B2', 'Dec 1'),
          ('LB-39952', 'DB-5612', 40, 40, 'Bay D1', 'Nov 14'), ('LB-40118', 'DB-5612', 28, 120, 'Bay D1', 'Dec 2'),
          ('LB-40077', 'JH-26', 52, 200, 'Shelf H3', 'Nov 30'), ('LB-40050', 'SC-3', 8, 36, 'Shelf H4', 'Nov 28')]
assert len(PICKS4) == 6
for s, n in NEED4.items():
    assert sum(p[2] for p in PICKS4 if p[1] == s) == n
assert 40 + 28 == 68 and PICKS4[2][2] == PICKS4[2][3]   # the oldest deck board label is used up first
assert all(p[2] <= p[3] for p in PICKS4)
# available on the planning screen (all labels of the item); DL-2616 is card 1's 352
AVAIL4 = {'DL-2616': ON_HAND['DL-2616'], 'DL-21012': 48, 'DB-5612': 160, 'JH-26': 200, 'SC-3': 36}
assert AVAIL4['DB-5612'] == 40 + 120
assert all(AVAIL4[s] >= n for s, n in NEED4.items())
