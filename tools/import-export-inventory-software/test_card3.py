#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/import-export-inventory-software/test_card3.py. The sums are asserted in numbers_check.py first, and
the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 122 + 55 + 46 = 223, $10,183.40, Dec 8 + 75 days = Feb 21, 125 + 15 = 140
from iex_tests import run_all, js, readonly_start, no_typing


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Reorder', 'start: the reorder screen')
    t = pgt(pg)
    f.check(not any(x in t for x in ('GJ-1L', str(sum(N.SUG)), 'PO-5141', 'Feb 21')), 'start: nothing about the critical items before Show Critical Items')
    readonly_start(pg, f, 'Tessaro Glass Works')


def listed(pg, f):
    f.check(txt(pg, ['c-oh', 'c-cm', 'c-in', 'c-sg']) == '%d|%d|%d|%d' % (sum(x[1] for x in N.CRIT), sum(x[2] for x in N.CRIT), sum(x[3] for x in N.CRIT), sum(N.SUG)), 'step 1: 109 on hand, 62 committed, 40 incoming, 223 suggested')
    f.check(txt(pg, ['sg-0', 'sg-1', 'sg-2']) == '|'.join(str(s) for s in N.SUG), 'step 1: suggested 122, 55, 46')
    t = pgt(pg)
    f.check('Critical Items' in t and 'All Items' not in t, 'step 1: opens on Critical Items, no All tab')


def item(pg, f):
    f.check(txt(pg, ['i-av', 'i-min']) == '%d|%d' % (N.CRIT[0][1] - N.CRIT[0][2], N.CRIT[0][4]), 'step 2: GJ-1L available 18, min 140')
    t = pgt(pg)
    f.check('75 days' in t and '125' in t and '15' in t, 'step 2: 75 days of sales 125 plus 15 safety')


def back(pg, f):
    f.check(js(pg, "return r.querySelectorAll('#pg .ck.on').length") == 0, 'step 3: back on the list, nothing selected')


def chosen(pg, f):
    f.check('Create Draft PO (3)' in pgt(pg), 'step 4: the primary button carries the count (3)')


def end(pg, f):
    f.check(txt(pg, ['d-tot', 'd-amt', 'd-exp']) == '%d|%s|Feb 21' % (sum(N.SUG), money(sum(N.AMT))), 'step 5: 223 cartons, $10,183.40, expected Feb 21')
    t = pgt(pg)
    f.check('Draft' in t and all(money(a) in t for a in N.AMT), 'step 5: Draft PO with 3 line amounts')


PLAN = [('Below min, 75 days away', str(sum(N.SUG))), ('The min covers the lead time', '140'),
        ('Three items to buy', 'GJ-2L'), ('One PO to one vendor', 'Create Draft PO (3)'),
        ('Ordered today, expected Feb 21', money(sum(N.AMT)))]
f = run_all(3, PLAN, ['223', 'Feb 21', 'PO-5141'], extra={'before': {0: start, 1: listed, 2: item, 3: back, 4: chosen}, 'after': end},
            drag=no_typing(3, 'Tessaro Glass Works'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
