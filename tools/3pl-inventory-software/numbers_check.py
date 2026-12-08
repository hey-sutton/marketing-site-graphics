"""Every number the 3PL cards show, asserted in Python before a card is built (build.py and the tests import this module,
so a wrong number stops the build). The cards compute the same numbers in JavaScript from the same constants; the tests
then read them off the screen. All names, lots and quantities are invented sample data for Kestrel Point Fulfillment.
Cards 1 to 4 exist for this key."""

# ---- card 2: receive a client delivery to bins against PO-4127 (client Larkmoor Naturals) ----
# (SKU, ordered, received, on hand before, bin)
PO2 = [('LN-LAV-8', 240, 240, 96, 'R-04-2'), ('LN-BALM-1', 600, 600, 150, 'S-02-4'), ('LN-CED-5', 360, 288, 0, 'R-05-1')]
ORDERED2 = sum(x[1] for x in PO2)
RECEIVED2 = sum(x[2] for x in PO2)
assert 240 + 600 + 360 == ORDERED2 == 1200                           # ordered on PO-4127
assert 240 + 600 + 288 == RECEIVED2 == 1128                          # received today
assert 360 - 288 == 72 and ORDERED2 - RECEIVED2 == 72                # LN-CED-5 short, still open on the PO
assert [x[3] + x[2] for x in PO2] == [336, 750, 288]                 # on hand after: 96 + 240, 150 + 600, 0 + 288
assert len(PO2) == 3 and len({x[4] for x in PO2}) == 3               # Receive Units (3), Print Labels (3), 3 bins

# ---- card 3: pick, pack and ship SO-20418 (client Brindlefen Pet Supply) ----
# label rows filled FIFO: (SKU, label, available, pick)
PICK3 = [('BF-SAL-8', 'L-50612', 18, 18), ('BF-SAL-8', 'L-51044', 40, 12), ('BF-ROPE-L', 'L-49873', 60, 24), ('BF-SHM-16', 'L-50730', 30, 12)]
LINES3 = [('BF-SAL-8', 30), ('BF-ROPE-L', 24), ('BF-SHM-16', 12)]
assert 18 + 12 == 30                                                  # BF-SAL-8 split across two labels, oldest first
assert [a - q for _, _, a, q in PICK3[:2]] == [0, 28]                # L-50612 emptied, L-51044 28 left
assert all(q <= a for _, _, a, q in PICK3)                           # no label is over picked
for sku, qty in LINES3:
    assert sum(q for s, _, _, q in PICK3 if s == sku) == qty         # every line picked in full
assert 30 + 24 + 12 == sum(q for *_, q in LINES3) == 66              # units on the order
assert len(PICK3) == 4                                                # Pick All (4)
BOXES3 = [[('BF-SAL-8', 30)], [('BF-ROPE-L', 24), ('BF-SHM-16', 12)]]
assert sum(q for _, q in BOXES3[0]) == 30 and 24 + 12 == sum(q for _, q in BOXES3[1]) == 36
assert 30 + 36 == 66 and len(BOXES3) == 2                             # Complete Fulfillment (2)
assert 5 - 1 == 4                                                     # To Fulfill before and after

# ---- card 4: online store orders in as sales orders (client Ottergate Baby Co) ----
NEW4 = [('SO-20431', 4), ('SO-20432', 3), ('SO-20433', 2)]
assert 4 + 3 + 2 == sum(u for _, u in NEW4) == 9                     # units in the new store orders
assert 5 + len(NEW4) == 8                                             # Unfulfilled before and after Refresh
LINES4 = [('OG-SWD-2', 2, 46), ('OG-BLK-1', 1, 11), ('OG-BIB-6', 1, 30)]   # (SKU, qty, available)
assert 2 + 1 + 1 == sum(q for _, q, _ in LINES4) == NEW4[0][1] == 4  # SO-20431
assert all(q <= a for _, q, a in LINES4)                              # every line In Stock
BLK4 = {'on_hand': 14, 'open': [('SO-20431', 1), ('SO-20433', 2)]}
assert 1 + 2 == sum(q for _, q in BLK4['open']) == 3
assert 14 - 3 == 11 == LINES4[1][2]                                   # OG-BLK-1 available
assert dict(BLK4['open'])['SO-20433'] == NEW4[2][1]                   # SO-20433 is 2 blankets

# ---- card 1: a bin for each client (Saltmarsh Trail Gear bins carry the SLT code) ----
BIN1 = [('SLT-TNT-2', 18), ('SLT-BAG-3', 24), ('SLT-PAD-1', 40)]       # items in SLT-05-02
PAD1 = [('SLT-05-02', 40), ('SLT-05-03', 16), ('REC-01', 48)]         # SLT-PAD-1 on hand by bin
MOVE1 = 48                                                            # TO-0318, REC-01 to SLT-05-02
assert 18 + 24 + 40 == sum(q for _, q in BIN1) == 82
assert 40 + 16 + 48 == sum(q for _, q in PAD1) == 104
assert MOVE1 == dict(PAD1)['REC-01'] and 48 - MOVE1 == 0              # the whole receiving pallet moves
assert 40 + MOVE1 == 88 and 82 + MOVE1 == 130                         # SLT-PAD-1 in the bin, bin total
assert sum(q for _, q in PAD1) - MOVE1 + MOVE1 == 104                 # On Hand unchanged by a transfer
