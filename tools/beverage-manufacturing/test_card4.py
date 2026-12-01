#!/usr/bin/env python3
"""Card 4 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/beverage-manufacturing/test_card4.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts the brief's sums first)
from bm_tests import run_all, js, testlib, readonly_checks


def ids(pg, *k):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % list(k))


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    readonly_checks(pg, f, {'il': 'TC-7714'})
    f.check(scr(pg) == 'Lot search', 'start: the lot field and an empty trace')
    t = js(pg, "return r.getElementById('pg').innerText")
    f.check(not any(x in t for x in ('200.0', '80.0', '120.0', 'B-0412', 'Harbor Market', 'Mar 15')), 'start: nothing derived from the lot shows')


def traced(pg, f):
    f.check(ids(pg, 'l-rc', 'l-us', 'l-oh') == '200.0 gal|80.0 gal|120.0 gal', 'step 1: 200.0 received, 80.0 used, 120.0 on hand')
    f.check('Mar 15, 2027' in testlib.win_text(pg), 'step 1: expires Mar 15, 2027')


def batches(pg, f):
    f.check(ids(pg, 'bu-0', 'bu-1').replace(' gal', '') == '50.0|30.0', 'step 2: B-0412 50.0 gal, B-0418 30.0 gal')
    f.check(ids(pg, 'fc-0', 'fc-1').replace(' cases', '') == '980|296', 'step 2: FG-0412 980 cases, FG-0418 296 cases')


def fg(pg, f):
    f.check(ids(pg, 'cc-0', 'cc-1', 'cc-2', 'cc-3') == '340|200|160|120', 'step 3: Harbor Market 340 (240 + 100), 200, 160, 120')
    f.check(ids(pg, 't-sh', 't-oh') == '820|456', 'step 3: 820 shipped, 456 on hand')
    if not js(pg, "return r.querySelector('.shot').classList.contains('ph')"):
        f.check(ids(pg, 'sh-0', 'sh-1', 'sh-2', 'sh-l') == '240|200|160|380', 'step 3: FG-0412 240 + 200 + 160 shipped, 380 on hand')


def end(pg, f):
    f.check('H-0142' in ids(pg, 'h-st'), 'step 4: hold H-0142 placed')


PLAN = [('Search the flagged supplier lot', '120.0'), ('See every batch it went into', 'B-0418'),
        ('Follow it to customers', 'Lakeside Foods'), ('Hold what is still on hand', 'H-0142')]
f = run_all(4, PLAN, ['820', 'H-0142'], extra={'before': {0: start, 1: traced, 2: batches, 3: fg}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
