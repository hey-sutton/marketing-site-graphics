#!/usr/bin/env python3
"""Card 4 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/lumber-inventory-software/test_card4.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts the BOM needs x 2, picks oldest first (40 + 28 = 68), $678.70 a package, $1,357.40
from lumber_tests import run_all, js, readonly_start, no_typing


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Planning', 'start: the planning screen')
    t = pgt(pg)
    f.check(not any(x in t for x in ('MO-3307', 'Juniper', 'LB-40250', 'JLH-0912')), 'start: nothing from inside SO-21488 before it is checked')
    readonly_start(pg, f, 'SO-21488')


def planned(pg, f):
    f.check(txt(pg, ['n-%d' % i for i in range(5)]) == '|'.join('%d %s' % (N.NEED4[s], u) for s, _, u, _ in N.BOM4), 'step 1: needs 26, 8, 68 pcs and 52, 8 ea for 2 packages')
    t = pgt(pg)
    f.check('No Stock' in t and t.count('In Stock') == 5, 'step 1: the package has No Stock, all five components In Stock')


def mo(pg, f):
    f.check(txt(pg, ['pk-%d' % i for i in range(6)]) == '|'.join('%d %s' % (p[2], 'ea' if p[1] in ('JH-26', 'SC-3') else 'pcs') for p in N.PICKS4), 'step 2: 6 picks, 40 + 28 deck boards')
    t = pgt(pg)
    f.check(t.index('LB-39952') < t.index('LB-40118') and 'Not Started' in t, 'step 2: oldest deck board label first, MO Not Started')


def output(pg, f):
    f.check(txt(pg, ['c-%d' % i for i in range(5)] + ['c-t', 'o-c1']) == '|'.join(money(x * N.PKG_QTY) for x in N.LINE4) + '|' + money(N.ROLLED * N.PKG_QTY) + '|' + money(N.ROLLED),
            'step 3: consumed 254.80 + 106.00 + 775.20 + 49.40 + 172.00 = $1,357.40, $678.70 a package')
    f.check('In Progress' in pgt(pg), 'step 3: MO In Progress')


def done(pg, f):
    f.check(txt(pg, ['m-aq', 'm-pk', 'm-lb']) == '2 ea|6 of 6|LB-40250', 'step 4: Actual Qty 2 ea, 6 of 6 picked, label LB-40250')
    f.check('Completed' in pgt(pg), 'step 4: MO Completed')


def end(pg, f):
    f.check(txt(pg, ['s-lb']) == 'LB-40250', 'step 5: the SO line is on LB-40250')
    t = pgt(pg)
    f.check('In Stock' in t and 'Unfulfilled' in t, 'step 5: line In Stock, order Unfulfilled and ready to fulfill')


PLAN = [('One package, five yard items', '68 pcs'), ('A manufacturing order from the BOM', 'LB-39952'),
        ('Picked from yard stock', money(N.ROLLED * N.PKG_QTY)), ('The packages get their own label', 'LB-40250'),
        ('Ready to ship', 'LB-40250')]
f = run_all(4, PLAN, ['LB-40250', 'SO-21488'], extra={'before': {0: start, 1: planned, 2: mo, 3: output, 4: done}, 'after': end},
            drag=no_typing(4, 'SO-21488'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
