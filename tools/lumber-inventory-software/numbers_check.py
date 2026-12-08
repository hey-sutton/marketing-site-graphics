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
