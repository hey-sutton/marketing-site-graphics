#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/industrial-distributor-inventory-software/test_card1.py. The sums are asserted in numbers_check.py
first, and the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 321.60 + 346.00 = 667.60, 130 + 40 = 170, 96 + 52 + 12 = 160, 24 + 40 = 64, 96 available
from ids_tests import run_all, js, readonly_start, no_typing


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Sales order', 'start: sales order SO-20614')
    t = pgt(pg)
    f.check(not any(x in t for x in (money(N.TOTAL), N.ITEM, 'Alias', str(N.UNITS))), 'start: nothing from the new line before it is added')
    f.check(txt(pg, ['t-l', 't-u', 't-tot']) == '%d|%d|%s' % (len(N.LINES), N.UNITS_BEFORE, money(sum(N.AMTS))), 'start: 3 lines, 130 units, $321.60')
    readonly_start(pg, f, N.ALIAS)


def added(pg, f):
    f.check(txt(pg, ['q-n', 'q-av', 'q-am', 't-l', 't-u', 't-tot']) == '%d|%d|%s|4|%d|%s' % (N.NEW_QTY, N.AVAIL_BEFORE, money(N.NEW_QTY * N.NEW_PRICE), N.UNITS, money(N.TOTAL)),
            'step 1: 40 at $8.65 = $346.00, 136 available; 4 lines, 170 units, $667.60')
    t = pgt(pg)
    f.check('Alias' in t and N.ITEM in t and N.ALIAS in t, 'step 1: RPC-88140 shows as an alias of BRG-6204')


def item(pg, f):
    f.check(txt(pg, ['i-oh', 'i-cm', 'i-av', 'i-al', 'i-bt']) == '%d|%d|%d|%d|%d' % (N.ON_HAND, sum(c[1] for c in N.COMMITTED), N.AVAIL, len(N.ALIASES), N.ON_HAND),
            'step 2: 160 on hand, 64 committed, 96 available, 3 aliases, bins total 160')
    t = pgt(pg)
    f.check(all(a[0] in t for a in N.ALIASES) and all(b[0] in t for b in N.BINS), 'step 2: the three aliases and the three bins')


def back(pg, f):
    f.check(txt(pg, ['t-st', 't-u', 't-tot']) == '4 of 4|%d|%s' % (N.UNITS, money(N.TOTAL)), 'step 3: 4 of 4 lines In Stock, 170 units, $667.60')


def pick(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['pk-l', 'pk-u']) == '0 of 4|%d' % N.UNITS and 'A-12' in t and N.ITEM in t, 'step 4: the pick is prefilled, BRG-6204 from A-12, 170 units')


def end(pg, f):
    f.check(txt(pg, ['pk-l', 'pk-u', 'pk-t']) == '4 of 4|%d|%d' % (sum(N.PICK), sum(N.PICK)), 'step 5: 4 of 4 lines, 100 + 6 + 24 + 40 = 170 units')
    f.check('Picked' in pgt(pg), 'step 5: lines Picked')


PLAN = [('Their part number finds your item', money(N.TOTAL)), ('Three numbers, one stocked item', 'KV-204SS'),
        ('Every line is in stock', '4 of 4'), ('It picks the stocked item', 'A-12'),
        ('Ordered by their number, picked as yours', '170')]
f = run_all(1, PLAN, ['170', N.ITEM], extra={'before': {0: start, 1: added, 2: item, 3: back, 4: pick}, 'after': end},
            drag=no_typing(1, N.ALIAS), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
