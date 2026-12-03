#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/chemicals/test_card1.py. The brief's sums are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts 450 + 420 + 330 + 180 + 120 = 1,500 gal and 175 + 500 + 550 + 275 = 1,500 gal)
from chem_tests import run_all, js, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Batch orders', 'start: the batch orders screen')
    t = pgt(pg)
    f.check('No batch order open' in t, 'start: no order open before Open order')
    f.check(not any(x in t for x in ('1,500 gal', 'ESW', 'formula v3', 'Water', 'Complete batch', 'PK-2041')), 'start: nothing derived from the order before Open order')
    readonly_start(pg, f, 'MO-2041')


def opened(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['t-bat']) == '1,500 gal' and 'T-4' in t and 'v3' in t and 'Exterior Satin White' in t, 'step 1: 1,500 gal Exterior Satin White, tank T-4, formula v3')
    f.check('ESW-1202A' not in t and 'Stock after' not in t, 'step 1: no lot and no deduction before Complete batch')


def completed(pg, f):
    f.check(txt(pg, ['u-0', 'u-1', 'u-2', 'u-3', 'u-4', 'u-tot']) == '450 gal|420 gal|330 gal|180 gal|120 gal|1,500 gal', 'step 2: 450 + 420 + 330 + 180 + 120 = 1,500 gal deducted')
    f.check(txt(pg, ['s-0', 's-1', 's-2', 's-3', 's-4']) == '2,550 gal|1,580 gal|570 gal|420 gal|280 gal', 'step 2: stock after 2,550, 1,580, 570, 420, 280 gal')
    f.check(txt(pg, ['t-lot']) == 'ESW-1202A', 'step 2: lot ESW-1202A assigned')


def lot(pg, f):
    t = pgt(pg)
    f.check('Lot ESW-1202A' in t and '1,500 gal' in t and 'T-4' in t, 'step 3: the lot record, 1,500 gal in tank T-4')


def filled(pg, f):
    f.check(txt(pg, ['f-0', 'f-1', 'f-2', 'f-3', 'f-tot']) == '175 gal|500 gal|550 gal|275 gal|1,500 gal', 'step 4: 175 + 500 + 550 + 275 = 1,500 gal filled')


def end(pg, f):
    f.check(txt(pg, ['s-0', 's-1', 's-2', 's-3']) == '235|140|16|3', 'step 5: 235 cans, 140 pails, 16 drums, 3 totes')


PLAN = [('Open a batch order', '1,500 gal'), ('Complete it and the BOM deducts', 'ESW-1202A'),
        ('The lot it made', 'Raw material lots'), ('Fill it into containers', '1,500 gal'),
        ('Stock by container size', '235')]
f = run_all(1, PLAN, ['235', '140', '16'], extra={'before': {0: start, 1: opened, 2: completed, 3: lot, 4: filled}, 'after': end},
            drag=no_typing(1, 'MO-2041'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
