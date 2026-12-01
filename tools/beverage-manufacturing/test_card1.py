#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/beverage-manufacturing/test_card1.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts the brief's sums first)
from bm_tests import run_all, js, testlib, readonly_checks


def ids(pg, *k):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % list(k))


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    readonly_checks(pg, f, {'bs': '500'})
    f.check(scr(pg) == 'Formula', 'start: the formula screen')
    f.check(ids(pg, 'b-0', 'b-1', 'b-2', 'b-3', 'b-4') == '4.0gal|8.0gal|10.0gal|6.0lb|78.0gal', 'start: base quantities per 100 gal')
    t = js(pg, "return r.getElementById('pg').innerText")
    f.check('$' not in t and '20.0' not in t and '390.0' not in t, 'start: no cost and no scaled quantity before Scale batch')


def opened(pg, f):
    t = testlib.win_text(pg)
    f.check(all(x in t for x in ('Flavor base', 'Sweetener blend', 'Tea concentrate')) and 'v4' in t and 'v5' in t, 'step 1: three sub formulas with their own versions')
    f.check('$' not in js(pg, "return r.getElementById('pg').innerText"), 'step 1: still no cost')


def scaled(pg, f):
    f.check(ids(pg, 'q-0', 'q-1', 'q-2', 'q-3', 'q-4') == '20.0gal|40.0gal|50.0gal|30.0lb|390.0gal', 'step 2: quantities times 5')
    f.check(ids(pg, 'tc') == '$3,255.00', 'step 2: batch cost $3,255.00')
    if not js(pg, "return r.querySelector('.shot').classList.contains('ph')"):
        f.check(ids(pg, 'k-g') == '$6.51', 'step 2: $6.51 per gal')


def v2(pg, f):
    f.check(ids(pg, 'q-0', 'q-4', 'c-0', 'tc') == '22.5gal|387.5gal|$1,395.00|$3,410.00', 'step 3: v2 flavor base 22.5 gal, $3,410.00')
    if not js(pg, "return r.querySelector('.shot').classList.contains('ph')"):
        f.check(ids(pg, 'k-g') == '$6.82', 'step 3: $6.82 per gal')


def end(pg, f):
    f.check(ids(pg, 'tc') == '$3,255.00' and ids(pg, 'q-0') == '20.0gal', 'step 4: back to v3, $3,255.00')


PLAN = [('Every layer is its own formula', 'Sweetener blend'), ('Scale to any batch size', '$3,255.00'),
        ('Compare versions side by side', '$3,410.00'), ('Cost follows the version', '$3,255.00')]
f = run_all(1, PLAN, ['$3,255.00', '$6.51'], extra={'before': {0: start, 1: opened, 2: scaled, 3: v2}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
