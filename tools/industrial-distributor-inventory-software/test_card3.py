#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/industrial-distributor-inventory-software/test_card3.py. The sums are asserted in numbers_check.py
first, and the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 259.50 + 79.20 + 48.00 = 386.70, + 52.20 = 438.90, 30 + 4 + 50 + 36 = 120
from ids_tests import run_all, js, readonly_start, no_typing

FN = 'PO_77120_Millbrook.pdf'


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Create from document', 'start: Create From Document')
    t = pgt(pg)
    f.check('No document uploaded' in t and not any(x in t for x in ('BRG-6204', 'Missing', money(sum(N.READY)), 'SO-20647')), 'start: nothing read before Upload')
    readonly_start(pg, f, FN)


def draft(pg, f):
    f.check(txt(pg, ['d-r', 'd-m', 'd-t', 'd-a0']) == '3 of 4|1|%s|%s' % (money(sum(N.READY)), money(N.DAMT[0])), 'step 1: 3 of 4 Ready, 1 Missing, $386.70, BRG-6204 line $259.50')
    t = pgt(pg)
    f.check('MPL-3310' not in t and 'alias' not in t.lower() and 'BRG-6204' in t and 'Needs Review' in t and 'Draft' in t, 'step 1: lines read by SKU, no alias wording, Ship By Needs Review, Draft')


def choose(pg, f):
    t = pgt(pg)
    f.check('PTFE TAPE 1/2 IN' in t and all(x[0] in t for x in N.TAPES), 'step 2: the line as read and the items to choose from')


def ready(pg, f):
    f.check(txt(pg, ['d-r', 'd-m', 'd-t', 'd-a3']) == '4 of 4|0|%s|%s' % (money(sum(N.DAMT)), money(N.DAMT[3])), 'step 3: 4 of 4 Ready, TP-12 $52.20, $438.90')


def confirmed(pg, f):
    t = pgt(pg)
    f.check('Needs Review' not in t and 'Dec 15' in t, 'step 4: Ship By Dec 15 confirmed')


def end(pg, f):
    f.check(txt(pg, ['o-u', 'o-t', 'o-po']) == '%d|%s|77120' % (sum(d[2] for d in N.DOC), money(sum(N.DAMT))), 'step 5: 120 units, $438.90, Customer PO # 77120')
    f.check('Unfulfilled' in pgt(pg), 'step 5: SO-20647 Unfulfilled')


PLAN = [('A draft order to review', money(sum(N.READY))), ('Pick the item for the Missing line', 'TP-12'),
        ('Every line is Ready', money(sum(N.DAMT))), ('The Ship By is confirmed', 'Dec 15'),
        ('Saved, with their PO number', '77120')]
f = run_all(3, PLAN, ['SO-20647', money(sum(N.DAMT))], extra={'before': {0: start, 1: draft, 2: choose, 3: ready, 4: confirmed}, 'after': end},
            drag=no_typing(3, FN), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
