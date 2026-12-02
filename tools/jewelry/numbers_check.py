"""Every sum in the jewelry brief, asserted in Python before a card is built (build.py imports this module). Grams are
held in tenths, carats in hundredths and money in cents, so every sum is exact. The cards compute the same numbers in
JavaScript from the same constants; the tests then read them off the screen. All data is invented."""

# ---- the brief's asserts, as written ----
# card 1 (grams in tenths, carats in hundredths)
assert 12000 - 850 == 11150
assert 240 - 2*20 == 200 and 12 - 2 == 10
# card 2 (cents)
assert 68*6200//10 == 42160 and 68*6800//10 == 46240
assert 42160 + 115000 + 14400 + 3800 + 15750 == 191110
assert 260000 - 191110 == 68890 and 68890*1000//260000 == 264
assert 46240 - 42160 == 4080 and 191110 + 4080 == 195190
assert 260000 - 195190 == 64810 and 64810*1000//260000 == 249
# card 3 (grams in tenths)
assert 1200 - 960 - 200 == 40 and 40*1000//1200 == 33
assert 10*96 == 960
# card 4
assert 5 + 4 + 3 == 12 and 5*20 == 100 and 4*20 == 80 and 3*20 == 60
assert 3 + 2 + 4 == 9

# ---- card 1: vault and stone lot ----
VAULT, ISSUE = 12000, 850                      # 1,200.0 g, 85.0 g
assert VAULT - ISSUE == 11150 and ISSUE == 850  # vault 1,115.0 g, Bench 2 85.0 g
LOT_N, CT_EACH, ISSUE_N = 12, 20, 2            # 12 stones at 0.20 ct
assert LOT_N * CT_EACH == 240 and ISSUE_N * CT_EACH == 40
assert (LOT_N - ISSUE_N, (LOT_N - ISSUE_N) * CT_EACH) == (10, 200)

# ---- card 2: costed BOM for CR-208 (cents) ----
GRAMS = 68                                     # 6.8 g in tenths
OLD, NEW, QUOTE = 6200, 6800, 260000
LINES = [GRAMS * OLD // 10, 115000, 8 * 1800, 3800, 35 * 4500 // 10]
assert LINES == [42160, 115000, 14400, 3800, 15750]
TOTAL = sum(LINES)
assert TOTAL == 191110
TOTAL2 = TOTAL - LINES[0] + GRAMS * NEW // 10
assert GRAMS * NEW // 10 - LINES[0] == 4080 and TOTAL2 == 195190
M1, M2 = QUOTE - TOTAL, QUOTE - TOTAL2
assert (M1, M2) == (68890, 64810)
# the page shows margin to one decimal, rounded: 26.496% is 26.5% and 24.927% is 24.9% (the brief's floor asserts
# above give 26.4 and 24.9; the brief's data text says 26.5, so the cards round)
assert round(M1 * 1000 / QUOTE) == 265 and round(M2 * 1000 / QUOTE) == 249

# ---- card 3: J-3040 metal (grams in tenths) ----
ISSUED, PIECES, EACH, RETURNED, EXPECTED = 1200, 10, 96, 200, 30
FINISHED = PIECES * EACH
assert FINISHED == 960
LOSS = ISSUED - FINISHED - RETURNED
assert LOSS == 40 and LOSS * 1000 // ISSUED == 33 and round(LOSS * 1000 / ISSUED) == 33   # 3.3 percent
assert LOSS - EXPECTED == 10                    # 1.0 g over the expected 3.0 g
SERIALS = ['SR-%d' % (5001 + i) for i in range(PIECES)]
assert SERIALS[0] == 'SR-5001' and SERIALS[-1] == 'SR-5010' and 'SR-5004' in SERIALS

# ---- card 4: SR-5004 and lot D-2207 ----
USE = [('J-3040', 5), ('J-3052', 4)]
ON_HAND = LOT_N - sum(n for _, n in USE)
assert ON_HAND == 3 and [n * CT_EACH for _, n in USE] + [ON_HAND * CT_EACH] == [100, 80, 60]
SHIPPED = [('Mercer Fine Jewelers', 5), ('Web store', 4)]
assert sum(n for _, n in SHIPPED) == 9 == sum(n for _, n in USE)
