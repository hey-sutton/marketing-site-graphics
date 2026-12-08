"""Every number the 3PL cards show, asserted in Python before a card is built (build.py and the tests import this module,
so a wrong number stops the build). The cards compute the same numbers in JavaScript from the same constants; the tests
then read them off the screen. All names, lots and quantities are invented sample data for Kestrel Point Fulfillment.
Only cards 2 and 3 exist for this key."""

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
