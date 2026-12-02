#!/usr/bin/env python3
"""Card 4 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/jewelry/test_card4.py. The brief's counts are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts 5 + 4 + 3 = 12 stones, 1.00 + 0.80 + 0.60 ct, 9 pieces)
from jewelry_tests import run_all, js, testlib, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.getElementById('pg').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Serial search', 'start: the serial search')
    t = pgt(pg)
    f.check(js(pg, "return r.querySelectorAll('.nd,.vr').length") == 0, 'start: an empty trace')
    f.check(not any(x in t for x in ('MB-0611', 'D-2207', 'SO-1188', 'J-3040')), 'start: nothing traced before the search')
    readonly_start(pg, f, 'SR-5004')


def found(pg, f):
    t = pgt(pg)
    f.check('MB-0611' in t and 'D-2207' in t, 'step 1: metal batch MB-0611 and stone lot D-2207')


def grades(pg, f):
    t = pgt(pg)
    f.check('VS1' in t and '0.20 ct' in t and 'J-3040' in t, 'step 2: job J-3040, 0.20 ct, VS1')


def order(pg, f):
    t = pgt(pg)
    f.check('SO-1188' in t and 'Mercer Fine Jewelers' in t, 'step 3: SO-1188 to Mercer Fine Jewelers')
    d = js(pg, "var i=r.getElementById('iq2');return i?[i.value,i.readOnly,i.getAttribute('tabindex')].join('|'):null")
    f.check(d == 'D-2207|true|-1', 'step 3: the stone lot field is prefilled and read only (%s)' % d)


def end(pg, f):
    f.check(txt(pg, ['u-0', 'u-1', 'u-oh', 'p-tot']) == '5 stones|4 stones|3 stones|9 pieces', 'step 4: J-3040 5, J-3052 4, 3 on hand, 9 pieces')
    if js(pg, "return !!r.getElementById('c-0')"):
        f.check(txt(pg, ['c-0', 'c-1', 'c-oh']) == '1.00 ct|0.80 ct|0.60 ct', 'step 4: 1.00, 0.80 and 0.60 ct')


PLAN = [('Search a serial number', 'MB-0611'), ('The metal and stones inside', 'VS1'),
        ('The order it shipped on', 'SO-1188'), ('Every piece from one stone lot', '9 pieces')]
f = run_all(4, PLAN, ['9 pieces', 'J-3052'], extra={'before': {0: start, 1: found, 2: grades, 3: order}, 'after': end},
            drag=no_typing(4, 'SR-5004'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
