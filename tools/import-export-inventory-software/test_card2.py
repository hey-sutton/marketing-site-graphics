#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/import-export-inventory-software/test_card2.py. The sums are asserted in numbers_check.py first, and
the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 160 committed, 300 incoming, balances before and after, 260 cartons on PO-5114
from iex_tests import run_all, js, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def phone(pg):
    return js(pg, "return r.querySelector('.shot').classList.contains('ph')")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Incoming', 'start: the incoming screen')
    t = pgt(pg)
    f.check(not any(x in t for x in ('SO-2236', '38 short', str(N.COMMITTED), 'Dec 19')), 'start: nothing about CP-24E before Show Incoming')
    readonly_start(pg, f, 'CP-24E')


def shown(pg, f):
    f.check(txt(pg, ['t-oh', 't-cm', 't-in', 't-sh']) == '%d|%d|%d|%d' % (N.ON_HAND, N.COMMITTED, N.INCOMING, -min(N.BEFORE)), 'step 1: 62 on hand, 160 committed, 300 incoming, 38 short')
    n = 3 if phone(pg) else len(N.BEFORE)
    f.check(txt(pg, ['bal-%d' % i for i in range(n)]) == '|'.join(N.SHOWN_BEFORE[:n]), 'step 1: running balance %s' % N.SHOWN_BEFORE[:n])
    f.check('-38' not in pgt(pg) and 'Short' in pgt(pg), 'step 1: no negative balance, 38 short with a Short chip')


def po(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['p-tot']) == str(N.OPEN_POS['PO-5114']) and 'Shipped' in t and 'Dec 18' in t, 'step 2: PO-5114 Shipped, 260 cartons, expected Dec 18')


def so(pg, f):
    t = pgt(pg)
    f.check('Short' in t and 'Dec 16' in t, 'step 3: SO-2236 CP-24E Short, Ship By Dec 16')


def dlg(pg, f):
    f.check(txt(pg, ['d-new']) == 'Dec 19', 'step 4: new Ship By Dec 19')


def end(pg, f):
    f.check(txt(pg, ['t-sb']) == 'Dec 19', 'step 5: Ship By Dec 19')
    f.check(txt(pg, ['t-low']) == str(min(N.AFTER)), 'step 5: lowest balance 22')
    f.check(txt(pg, ['bal-%d' % i for i in range(len(N.AFTER))]) == '|'.join(str(b) for b in N.AFTER), 'step 5: running balance %s' % N.AFTER)


PLAN = [('What lands against what is sold', '38 short'), ('Expected Dec 18', 'PO-5114'),
        ('The order that ships first', 'SO-2236'), ('Move the date past the arrival', 'Dec 19'),
        ('No order ships before its stock', 'Dec 19')]
f = run_all(2, PLAN, ['202', 'Dec 19'], extra={'before': {0: start, 1: shown, 2: po, 3: so, 4: dlg}, 'after': end},
            drag=no_typing(2, 'CP-24E'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
