#!/usr/bin/env python3
"""Card 4 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/industrial-distributor-inventory-software/test_card4.py. The sums are asserted in numbers_check.py first,
and the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 86.00 + 25.60 + 19.50 + 12.30 + 29.80 = 173.20, 19 units, PO 56.80 + 14.80 + 11.20 + 7.20 + 18.20 = 108.20
from ids_tests import run_all, js


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    f.check(scr(pg) == 'Sales order', 'start: the saved draft order SO-30452')
    t = pgt(pg)
    f.check('Bulk add items' in t and 'No items yet' in t and 'Draft' in t, 'start: Draft order, no lines, Bulk add items')
    f.check(not any(x in t for x in (money(N.TOTAL4), 'PO-1043', 'BRG-6309-2RS', 'Gearbox')), 'start: nothing from the list yet')


def pasted(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Bulk add items' and 'Bulk add items from CSV' in t and 'Paste CSV' in t and 'Choose CSV file' in t and 'Add to order' in t, 'step 1: the Bulk add items from CSV window')
    f.check(all(x[0] + ' %d' % x[1] in t for x in N.R4) and 'Gearbox oil 80W90 5 gal' in t, 'step 1: the six pasted rows')


def added(pg, f):
    f.check(txt(pg, ['t-l', 't-un', 't-tt', 'q-0', 'q-1', 'q-2', 'q-3', 'q-4', 'a-0', 'a-1', 'a-2', 'a-3', 'a-4', 't-u', 't-tot']) == '|'.join(
        ['5', str(N.UNITS4), money(N.TOTAL4)] + [str(x[1]) for x in N.R4] + [money(a) for a in N.SELL] + [str(N.UNITS4), money(N.TOTAL4)]), 'step 2: 5 lines, 19 units, $173.20 (86.00 + 25.60 + 19.50 + 12.30 + 29.80)')
    t = pgt(pg)
    f.check('Import complete: 5 line(s) added, 1 row(s) could not be matched to items.' in t and 'Gearbox oil 80W90 5 gal' in t, 'step 2: import message and the unmatched row flagged')


def saved(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['t-l', 't-u', 't-tot']) == '5|%d|%s' % (N.UNITS4, money(N.TOTAL4)) and 'Convert to purchase order' in t and 'could not be matched' not in t, 'step 3: saved, 5 lines, 19 units, $173.20, the menu has Convert to purchase order')


def end(pg, f):
    f.check(txt(pg, ['pq-0', 'pq-1', 'pq-2', 'pq-3', 'pq-4', 'pa-0', 'pa-1', 'pa-2', 'pa-3', 'pa-4', 'po-u', 'po-t']) == '|'.join(
        [str(x[1]) for x in N.R4] + [money(a) for a in N.BUY] + [str(N.UNITS4), money(N.PO_TOTAL)]), 'step 4: PO-1043, 56.80 + 14.80 + 11.20 + 7.20 + 18.20 = $108.20, 19 units')
    t = pgt(pg)
    f.check('Draft' in t and 'Keystone Drive Supply' in t and 'Successfully converted to purchase order' in t and 'Halvern Industrial Supply' in t, 'step 4: a Draft for the vendor, shipping to the default address')


PLAN = [('Paste the repair list', 'Add to order'), ('Matched lines in, the rest flagged', money(N.TOTAL4)),
        ('Review, then save', 'Convert to purchase order'), ('Buy the job from its vendor', money(N.PO_TOTAL))]
f = run_all(4, PLAN, ['PO-1043', money(N.PO_TOTAL), 'Keystone Drive Supply'], extra={'before': {0: start, 1: pasted, 2: added, 3: saved}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
