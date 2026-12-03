#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/chemicals/test_card2.py. The brief's sums are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts $420.00, 231.00 + 38.00 + 3.50 + 0.50 = $273.00, $4.28, $277.40, $4.29)
from chem_tests import run_all, js, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Formulas', 'start: the formulas screen')
    t = pgt(pg)
    f.check('No formula open' in t, 'start: no formula open before Open formula')
    f.check(not any(x in t for x in ('$', 'PD-210', 'Interior Eggshell IE-210', 'IE-210-55', 'Version 3')), 'start: no levels, costs or packaging before Open formula')
    readonly_start(pg, f, 'IE-210')


def opened(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['c-pd', 'c-bulk', 'c-gal']) == '$135.00|$420.00|$4.20', 'step 1: PD-210 $135.00, bulk $420.00, $4.20 a gallon')
    f.check(all(x in t for x in ('Water', 'Resin', 'Pigment dispersion', 'Pigment slurry', 'Additives')), 'step 1: the formula in levels')


def drum(pg, f):
    f.check(txt(pg, ['d-0', 'd-1', 'd-2', 'd-3', 'd-tot']) == '$231.00|$38.00|$3.50|$0.50|$273.00', 'step 2: 231.00 + 38.00 + 3.50 + 0.50 = $273.00')
    f.check('10 drums' not in pgt(pg), 'step 2: no conversion before Convert')


def conv(pg, f):
    f.check(txt(pg, ['cv-d', 'cv-t']) == '10 drums|2 totes', 'step 3: 550 gal is 10 drums or 2 totes')


def priced(pg, f):
    f.check(txt(pg, ['c-pd', 'c-bulk', 'c-gal', 'd-tot']) == '$143.00|$428.00|$4.28|$277.40', 'step 4: slurry $4.60, PD-210 $143.00, bulk $4.28 a gallon, drum $277.40')


def end(pg, f):
    f.check(txt(pg, ['v-res', 'v-add', 'v-gal']) == '44 gal|11 gal|$4.29', 'step 5: version 4, resin 44 gal, additives 11 gal, $4.29')


PLAN = [('A formula in levels', 'PD-210'), ('Packaging in the BOM', '$273.00'),
        ('Units that stay fixed', '2 totes'), ('A price rolls through the levels', '$277.40'),
        ('Save a new version', '$4.29')]
f = run_all(2, PLAN, ['$4.29', '44 gal'], extra={'before': {0: start, 1: opened, 2: drum, 3: conv, 4: priced}, 'after': end},
            drag=no_typing(2, 'IE-210'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
