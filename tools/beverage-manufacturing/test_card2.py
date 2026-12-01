#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/beverage-manufacturing/test_card2.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts the brief's sums first)
from bm_tests import run_all, js, testlib, readonly_checks


def ids(pg, *k):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % list(k))


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    readonly_checks(pg, f, {'rn': 'Run 118, 800 gal Citric Sparkling Tea'})
    f.check(scr(pg) == 'Run check', 'start: the run check screen')
    f.check(js(pg, "return r.querySelectorAll('.pl .row:not(.h)').length") == 0, 'start: the table is only a header')
    t = js(pg, "return r.getElementById('pg').innerText")
    f.check(not any(x in t for x in ('32.0', '20.0', '12.0', 'Short', '$')), 'start: nothing derived from the run shows')


def checked(pg, f):
    f.check(ids(pg, 'nd-0', 'nd-1', 'nd-2', 'nd-3') in ('32.0gal|64.0gal|80.0gal|48.0lb', '32.0|64.0|80.0|48.0'), 'step 1: need 32.0, 64.0, 80.0, 48.0')
    f.check(js(pg, "return r.querySelectorAll('.c-bad').length") == 0, 'step 1: nothing flagged yet')
    if not js(pg, "return r.querySelector('.shot').classList.contains('ph')"):
        f.check(ids(pg, 'fr-0', 'fr-1', 'fr-2', 'fr-3') == '20.0|110.0|85.0|80.0', 'step 1: free to use 20.0, 110.0, 85.0, 80.0')


def flagged(pg, f):
    f.check(ids(pg, 'st-0') == 'Short 12.0' and js(pg, "return r.querySelectorAll('.pl .c-bad').length") == 1, 'step 2: only the flavor base is short, 12.0')


def ing(pg, f):
    f.check(ids(pg, 'i-oh', 'i-ib', 'i-cl', 'i-fr') == '40.0 gal|0.0 gal|20.0 gal|20.0 gal', 'step 3: 40.0 on hand, 0.0 inbound, 20.0 claimed, 20.0 free')
    f.check(ids(pg, 'i-sh') == '12.0 short', 'step 3: 12.0 short')
    f.check(js(pg, "return [].every.call(r.querySelectorAll('.pg button'),function(b){var c=getComputedStyle(b).backgroundColor;return c.indexOf('185, 28, 28')<0&&c.indexOf('220, 38, 38')<0})"), 'step 3: no red buttons')


def end(pg, f):
    f.check(ids(pg, 'o-q', 'o-t') == '12.0|$744.00', 'step 4: 12.0 gal at $62.00 = $744.00')


PLAN = [('Check stock before the batch starts', 'Tea concentrate'), ('One ingredient is short', 'Short 12.0'),
        ('Nothing inbound to cover it', '0.0 gal'), ('Order the gap', '$744.00')]
f = run_all(2, PLAN, ['$744.00', 'PO-3318'], extra={'before': {0: start, 1: checked, 2: flagged, 3: ing}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
