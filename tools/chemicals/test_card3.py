#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/chemicals/test_card3.py. The brief's sums are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts 825 - 120 - 180 = 525, 2 + 13 + 47 = 62, 7 + 28 + 27 = 62, 300 + 120 + 120 + 60 = 600)
from chem_tests import run_all, js, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Lot search', 'start: the lot search screen')
    t = pgt(pg)
    f.check('No lot searched' in t, 'start: no trace before Search')
    f.check(not any(x in t for x in ('825', 'MO-2052', 'MO-2060', 'ALP-2052', 'Harborline', 'Flatting slurry')), 'start: nothing derived from the lot before Search')
    readonly_start(pg, f, 'MS-2290')


def found(pg, f):
    f.check(txt(pg, ['l-rec']) == '825 gal', 'step 1: lot MS-2290, 825 gal received')
    f.check('MO-2052' not in pgt(pg), 'step 1: no batches before Show batches')


def batches(pg, f):
    f.check(txt(pg, ['b-0', 'b-1', 'l-left']) == '120 gal|180 gal|525 gal', 'step 2: MO-2052 120 gal, MO-2060 180 gal, 525 gal left')
    f.check('13 drums' not in pgt(pg), 'step 2: no containers before List containers')


def containers(pg, f):
    f.check(txt(pg, ['c-t', 'c-d', 'c-p', 'c-tot']) == '2 totes|13 drums|47 pails|62', 'step 3: 2 totes + 13 drums + 47 pails = 62')
    f.check('Harborline' not in pgt(pg), 'step 3: no customers before Show customers')


def customers(pg, f):
    f.check(txt(pg, ['cu-0', 'cu-1', 'cu-2', 'cu-tot']) == '7|28|27|62', 'step 4: 7 + 28 + 27 = 62 containers')


def end(pg, f):
    f.check(txt(pg, ['r-0', 'r-1', 'r-2', 'r-3', 'r-tot']) == '300 gal|120 gal|120 gal|60 gal|600 gal', 'step 5: 300 + 120 + 120 + 60 = 600 gal')


PLAN = [('Search a raw material lot', '825 gal'), ('Every batch that used it', '525 gal'),
        ('Down to the container', '47 pails'), ('Every customer who received it', 'Seaview Paint Center'),
        ('One drum back to its lots', 'EX-5104')]
f = run_all(3, PLAN, ['600 gal', 'MS-2290'], extra={'before': {0: start, 1: found, 2: batches, 3: containers, 4: customers}, 'after': end},
            drag=no_typing(3, 'MS-2290'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
