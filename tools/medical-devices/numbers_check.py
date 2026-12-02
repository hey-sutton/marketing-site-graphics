"""Every sum in the medical devices brief, asserted in Python before a card is built (build.py imports this module).
Money is held in cents and quantities in whole units (resin in whole kilograms), so every sum is exact. The cards
compute the same numbers in JavaScript from the same constants; the tests then read them off the screen.
All names, lots and quantities are invented sample data."""

# ---- the brief's asserts, as written in the README ----
# card 1
assert 200 + 300 == 500                       # WO-0412 + WO-0419 devices
assert 260 + 240 == 500                       # Lakeview Hospital + Summit Surgical
# card 2 (cents)
assert 412 + 286 + 148 + 22 + 96 + 310 == 1274
assert 412 + 311 + 148 + 22 + 96 + 310 == 1299 and 1299 - 1274 == 25
assert 2 * 1274 == 2548 and 2548 + 180 + 40 == 2768
# card 3
assert 497 + 3 == 500
# card 4
assert 600 + 1200 == 1800 and 1800 - 1200 == 600
assert 500 * 2 == 1000 and 1000 - 600 == 400

# ---- card 1: resin lot PC-4471, the builds it went into, the customers it reached ----
BUILDS = [('WO-0412', 200), ('WO-0419', 300)]
DEVICES = sum(n for _, n in BUILDS)
assert DEVICES == 500
# where the devices went, per build: WO-0412 all to Lakeview, WO-0419 split
SHIPPED = {'WO-0412': [('Lakeview Hospital', 200)], 'WO-0419': [('Lakeview Hospital', 60), ('Summit Surgical', 240)]}
for wo, n in BUILDS:
    assert sum(q for _, q in SHIPPED[wo]) == n
CUST = {}
for rows in SHIPPED.values():
    for c, q in rows:
        CUST[c] = CUST.get(c, 0) + q
assert CUST == {'Lakeview Hospital': 260, 'Summit Surgical': 240} and sum(CUST.values()) == DEVICES
# resin: 0.4 kg per housing is 2 kg per 5 devices; received 250 kg, used 200 kg, 50 kg left, all of it held
RECEIVED_KG = 250
USED_KG = [n * 2 // 5 for _, n in BUILDS]
assert USED_KG == [80, 120] and sum(USED_KG) == 200
LEFT_KG = RECEIVED_KG - sum(USED_KG)
assert LEFT_KG == 50
HELD_KG, AVAIL_AFTER_HOLD = LEFT_KG, LEFT_KG - LEFT_KG
assert (HELD_KG, AVAIL_AFTER_HOLD) == (50, 0)
# serial SN-100238 is on WO-0412, whose serials run SN-100101 to SN-100300
assert 100101 <= 100238 <= 100101 + 200 - 1

# ---- card 2: infusion set IS-200, revisions E and F (cents) ----
REV_E = [('Housing', 412), ('Tubing', 286), ('Connector', 148), ('Label', 22), ('Packaging', 96), ('Labor', 310)]
REV_F = [(p, 311 if p == 'Tubing' else c) for p, c in REV_E]
E, F = sum(c for _, c in REV_E), sum(c for _, c in REV_F)
assert (E, F, F - E) == (1274, 1299, 25)
assert [p for (p, a), (_, b) in zip(REV_E, REV_F) if a != b] == ['Tubing']   # one line changes
assert 2 * 74 == 148                          # the connector line is 2 connectors at $0.74
# cost per level: the device, then its three sub assemblies plus labor
LEVELS_F = [('Housing assembly', 412 + 148), ('Tubing set', 311), ('Label and packaging', 22 + 96), ('Labor', 310)]
assert [c for _, c in LEVELS_F] == [560, 311, 118, 310] and sum(c for _, c in LEVELS_F) == F
LEVELS_E = [('Housing assembly', 412 + 148), ('Tubing set', 286), ('Label and packaging', 22 + 96), ('Labor', 310)]
assert sum(c for _, c in LEVELS_E) == E
KIT = [('Infusion set IS-200, rev E, 2 x $12.74', 2 * E), ('Tray', 180), ('Instructions for use', 40)]
assert sum(c for _, c in KIT) == 2768

# ---- card 3: work order WO-0412 ----
WO_QTY, TESTED, PASS, FAIL = 500, 500, 497, 3
assert TESTED == WO_QTY and PASS + FAIL == TESTED
RECEIVED_TO_HOLD = PASS
assert RECEIVED_TO_HOLD == 497
ROUTE = ['Kitting', 'Assembly', 'Testing', 'Labeling', 'Final inspection']
assert len(ROUTE) == 5                        # the operator log shows five steps
KIT_LINES = [('Housing', 'MH-2210', 500), ('Tubing', 'TB-0907', 500), ('Connector', 'CN-3315', 1000),
             ('Flow sensor board', 'FB-1184', 500), ('Label', 'LB-0562', 500)]
assert KIT_LINES[2][2] == 2 * WO_QTY and all(q == WO_QTY for p, _, q in KIT_LINES if p != 'Connector')

# ---- card 4: connector CN-100, the hold, the build check and the PO ----
ON_HAND, HELD = 600, 1200
assert ON_HAND + HELD == 1800
ON_HAND_AFTER = ON_HAND + HELD
COMMITTED = 1200
FREE = ON_HAND_AFTER - COMMITTED
assert (ON_HAND_AFTER, FREE) == (1800, 600)
BUILD_DEVICES, PER_DEVICE = 500, 2
NEED = BUILD_DEVICES * PER_DEVICE
SHORT = NEED - FREE
assert (NEED, SHORT) == (1000, 400)
PO_QTY = SHORT
assert PO_QTY == 400
ON_ORDER_BEFORE, ON_ORDER_AFTER = 0, PO_QTY
assert ON_ORDER_AFTER == 400

# ---- card 2 extras the screen shows ----
assert F - 310 == 989                         # material per device, rev F, $9.89
assert 180 + 40 == 220                        # tray and instructions, $2.20

# ---- card 4 extras the screen shows ----
COMMITS = [('WO-0419', 600), ('WO-0421', 400), ('WO-0428', 200)]
assert sum(q for _, q in COMMITS) == COMMITTED == 1200
assert 300 * PER_DEVICE == 600                # WO-0419 is 300 infusion sets at 2 connectors each
assert PO_QTY * 74 == 29600                   # PO for 400 connectors at $0.74 is $296.00
