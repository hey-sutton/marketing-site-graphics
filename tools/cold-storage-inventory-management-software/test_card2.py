#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/cold-storage-inventory-management-software/test_card2.py. The sums are asserted in numbers_check.py
first, and the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 48 + 64 + 30 = 142, counted 45 + 64 + 32 = 141, changes -3 and +2, net -1
from cs_tests import run_all, js, readonly_start, no_typing


def sg(n):
    return ('+' if n > 0 else '') + str(n)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    f.check(scr(pg) == 'Select inventory', 'start: New adjustment, Select inventory step')
    t = pgt(pg)
    f.check(all(x[0] in t for x in N.FZ) and txt(pg, ['sel-n']) == '0', 'start: the 6 labels at Freezer 2, nothing selected')
    f.check(all(h in t for h in ('Item', 'Label #', 'SKU', 'Bin', 'Qty in stock', 'Location', 'Select inventory', 'Set quantities & submit')), 'start: columns and the three steps')
    f.check('ADJ-0188' not in t and 'Cycle count' not in t, 'start: nothing from the finished adjustment')
    readonly_start(pg, f, '71290, 71318')


def scanned(pg, f):
    f.check(txt(pg, ['sel-n']) == str(N.ADJ_ITEMS), 'step 1: 2 items selected')
    n = js(pg, "return r.querySelectorAll('#pg .cbx.on').length")
    f.check(n == 2, 'step 1: two rows ticked (71290 and 71318), 71301 left out (%d)' % n)


def quantities(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Set quantities' and txt(pg, ['nq-0', 'nq-1']) == '%d|%d' % (N.BINQ[0][4], N.BINQ[2][4]), 'step 2: Qty before 48 and 30, new quantity 48 and 30 (Adjust by 0)')
    f.check('Adjust by' in t and 'Create adjustment' in t and js(pg, "return r.getElementById('b-cr').classList.contains('off')"), 'step 2: Create adjustment is disabled, reason and notes empty')


def counted(pg, f):
    f.check(txt(pg, ['nq-0', 'nq-1', 'ch-0', 'ch-1', 'net']) == '%d|%d|%s|%s|%s' % (N.COUNT['71290'], N.COUNT['71318'], sg(N.CHG['71290']), sg(N.CHG['71318']), sg(N.NET)),
            'step 3: counted 45 and 32, changes -3 and +2, net -1')
    f.check("logged with your name and today's date" in pgt(pg), "step 3: 'logged with your name and today's date'")


def reason(pg, f):
    t = pgt(pg)
    f.check('Cycle count' in t and 'Bin F2-04 count' in t and not js(pg, "return r.getElementById('b-cr').classList.contains('off')"), 'step 4: reason Cycle count, notes Bin F2-04 count, Create adjustment enabled')


def created(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Adjustments' and 'Successfully created inventory adjustment' in t and N.ADJ_NO in t and 'Completed' in t, 'step 5: ADJ-0188 Completed')
    f.check(txt(pg, ['a-i']) == str(N.ADJ_ITEMS) and all(x in t for x in ('D. Okafor', 'Freezer 2', 'Cycle count', 'Bin F2-04 count')), 'step 5: 2 items, D. Okafor, Freezer 2, Cycle count, Bin F2-04 count')


def end(pg, f):
    f.check(txt(pg, ['e-0', 'e-1', 'e-2']) == '|'.join('%d cs' % N.AFTER[l] for l in ('71290', '71301', '71318')), 'step 6: 45, 64 and 32 cs on the three labels')
    f.check(txt(pg, ['bt']) == str(sum(N.AFTER.values())) and 'F2-04' in pgt(pg), 'step 6: bin F2-04 holds 45 + 64 + 32 = 141 cs')


PLAN = [('Scan the pallets that are off', '2 items selected'), ('Nothing changes until you submit', 'Set quantities & submit'),
        ('Type what you counted', 'Net'), ('Every adjustment has a reason', 'Bin F2-04 count'),
        ('The count is in the adjustment list', N.ADJ_NO), ('Freezer 2 now matches the count', '141')]
f = run_all(2, PLAN, ['141', 'F2-04'], extra={'before': {0: start, 1: scanned, 2: quantities, 3: counted, 4: reason, 5: created}, 'after': end},
            drag=no_typing(2, '71290, 71318'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
