#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/project-based-inventory-software/test_card3.py. The sums are asserted in numbers_check.py first, and
the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 5 match + 3 differ = 8, net -6 - 2 + 1 = -7 units
from pbi_tests import run_all, js, readonly_start, no_typing


def sm(x):
    return ('-' if x < 0 else '+') + '${:,.2f}'.format(abs(x))


def sg(n):
    return ('+' if n > 0 else '') + str(n)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Count', 'start: the count screen')
    t = pgt(pg)
    f.check(not any(x in t for x in ('FLT-162', 'Needs Review', 'Variances')), 'start: no count lines before Start Count')
    readonly_start(pg, f, 'Truck 6')


def counted(pg, f):
    f.check(txt(pg, ['c-m', 'c-d']) == '%d|%d' % (len(N.COUNT) - len(N.VAR), len(N.VAR)), 'step 1: 5 match, 3 differ')
    t = pgt(pg)
    f.check(all(c[0] in t for c in N.COUNT), 'step 1: all 8 items on the count sheet')


def variances(pg, f):
    f.check(txt(pg, ['v-0', 'v-1', 'v-2']) == '|'.join(sg(v[1]) for v in N.VAR), 'step 2: -6, -2, +1')
    f.check('Needs Review' in pgt(pg) and 'Cycle Count' in pgt(pg), 'step 2: two rows need a reason, FC-18 is Cycle Count')


def coded(pg, f):
    t = pgt(pg)
    f.check(t.count('Used on Job') >= 2 and 'Needs Review' not in t and txt(pg, ['v-c']) == '3 of 3', 'step 3: 2 rows Used on Job, 3 of 3 coded')


def review(pg, f):
    f.check(txt(pg, ['rv-n']) == sg(N.NET), 'step 4: net -7 units')
    f.check(txt(pg, ['rv-0', 'rv-1', 'rv-2']) == '|'.join('%d›%d ea' % (c[1], c[2]) for c in N.COUNT if c[1] != c[2]).replace('›', ' › '), 'step 4: Truck 6 16 to 10, 7 to 5, 4 to 5')
    f.check('$' not in js(pg, "return r.querySelector('.fwin').innerText"), 'step 4: no dollar value on the card')


def end(pg, f):
    f.check(txt(pg, ['lg-n']) == sg(N.NET), 'step 5: net -7 units recorded')
    f.check('$' not in js(pg, "return r.querySelector('.fwin').innerText"), 'step 5: no dollar value on the card')
    f.check(txt(pg, ['oh-0', 'oh-1', 'oh-2']) == '10 ea|5 ea|5 ea', 'step 5: Truck 6 on hand 10, 5, 5')
    f.check(pgt(pg).count('Recorded') >= 3, 'step 5: 3 adjustments Recorded')


PLAN = [('The truck, counted', 'Truck 6'), ('Only what differs', 'FC-18'), ('Every change gets a reason', 'Used on Job'),
        ('Check it before it posts', 'Truck 6'), ('In the ledger, for good', 'Recorded')]
f = run_all(3, PLAN, ['Recorded', 'Truck 6'], extra={'before': {0: start, 1: counted, 2: variances, 3: coded, 4: review}, 'after': end},
            drag=no_typing(3, 'Truck 6'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
