#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout, variety, timing, navigation and phone checks, plus the
neutral wording rule: a later stage is never shown as locked or blocked and nothing on the stage rail is red.
Run: python3 tools/beverage-manufacturing/test_card3.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts the brief's sums first)
from bm_tests import run_all, js, testlib, readonly_checks


def ids(pg, *k):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % list(k))


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


NEUTRAL = r'''var bad=[].filter.call(r.querySelectorAll('.rl *,.vl *,.pg .bt'),function(e){var s=getComputedStyle(e);return /185, 28, 28|220, 38, 38|254, 226, 226/.test(s.color+s.backgroundColor+s.borderColor)});
return {red:bad.length+r.querySelectorAll('.pg .c-bad').length,txt:/lock|block/i.test(r.getElementById('pg').innerText)}'''


def neutral(pg, f, when):
    d = js(pg, NEUTRAL)
    f.check(d['red'] == 0 and not d['txt'], '%s: stages are neutral, nothing red, no lock or block wording' % when)


def start(pg, f):
    readonly_checks(pg, f, {'fo': '7,840'})
    f.check(scr(pg) == 'Run', 'start: the run screen')
    f.check(ids(pg, 'sv-0', 'sv-1').replace(' ', '').startswith('500.0'), 'start: mixing 500.0 closed')
    f.check('498.0' in ids(pg, 'sv-1'), 'start: blending 498.0 closed')
    f.check('Up next' in testlib.win_text(pg), 'start: packaging is up next')
    t = js(pg, "return r.getElementById('pg').innerText")
    f.check(not any(x in t for x in ('98.0%', '980', '160 bottles')), 'start: nothing derived from the filling count shows')
    neutral(pg, f, 'start')


def logged(pg, f):
    f.check('7,840' in ids(pg, 'sv-2'), 'step 1: filling 7,840 logged')
    if not js(pg, "return r.querySelector('.shot').classList.contains('ph')"):
        f.check(ids(pg, 'f-p') == '98.0%' and ids(pg, 'sp-1') == '99.6% of target', 'step 1: filling 98.0%, blending 99.6%')
        f.check('160 bottles under target, 2.0%' in ids(pg, 'f-u'), 'step 1: 160 under target, 2.0%')
    neutral(pg, f, 'step 1')


def pack(pg, f):
    f.check(ids(pg, 'p-c') == '980', 'step 2: 7,840 / 8 = 980 cases')
    neutral(pg, f, 'step 2')


def summ(pg, f):
    f.check(ids(pg, 'tp-0', 'tp-1', 'tp-2', 'tp-3').replace(' ', '') in ('100.0%|99.6%|98.0%|98.0%',), 'step 3: 100.0, 99.6, 98.0, 98.0 percent')
    f.check(ids(pg, 'fg-v') == '+980 cases', 'step 3: finished goods +980 cases')


def end(pg, f):
    f.check(ids(pg, 'g-a') in ('+980 cases', '+980'), 'step 4: 980 cases added to stock')


PLAN = [('Log output as the stage ends', '7,840'), ('Each stage has its own work order', '980'),
        ('Target against actual', '99.6%'), ('Finished goods update on close', 'FG-2041')]
f = run_all(3, PLAN, ['980', 'FG-2041'], extra={'before': {0: start, 1: logged, 2: pack, 3: summ}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
