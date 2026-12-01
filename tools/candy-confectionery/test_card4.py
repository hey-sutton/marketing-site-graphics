#!/usr/bin/env python3
"""Card 4 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/candy-confectionery/test_card4.py. The brief's sums are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts 98.0%, 1,960 bags, 490 kits and 160.0 + 140.0 + 40.0 + 60.0 = 400.0 kg)
from candy_tests import run_all, js, testlib, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Manufacturing order', 'start: MO 3308')
    t = js(pg, "return r.getElementById('pg').innerText")
    f.check(not any(x in t for x in ('98.0', '1,960', '490', '160.0')), 'start: no yield, bags, kits or deductions before the cook is logged')
    f.check(js(pg, "return [].map.call(r.querySelectorAll('.sp,.vs .st'),function(e){return e.className}).join('|')").count('lk') == 2, 'start: cook open, cure and pack locked')
    readonly_start(pg, f, '392.0')


def cooked(pg, f):
    f.check(txt(pg, ['k-yld']) == '98.0%', 'step 1: yield 98.0% (392.0 of 400.0 kg)')
    f.check('392.0 kg' in testlib.win_text(pg), 'step 1: actual 392.0 kg')


def cured(pg, f):
    f.check('24 hours' in testlib.win_text(pg), 'step 2: the cure runs 24 hours')


def packed(pg, f):
    f.check(txt(pg, ['k-bags', 'k-kits']) == '1,960|490', 'step 3: 1,960 bags of 200 g, 490 kits of 4')


def end(pg, f):
    f.check(txt(pg, ['d-0', 'd-1', 'd-2', 'd-3', 'd-tot', 'f-kits']).replace(' kits', '') == '160.0 kg|140.0 kg|40.0 kg|60.0 kg|400.0 kg|490', 'step 4: deductions 160.0 + 140.0 + 40.0 + 60.0 = 400.0 kg, 490 kits in stock')
    f.check('GM-3308' in testlib.win_text(pg), 'step 4: the kits enter stock as lot GM-3308')


PLAN = [('Cook, cure and pack on one order', '98.0%'), ('Yield recorded after the cook', '24 hours'),
        ('Packed into bags and kits', '1,960'), ('Stock and ingredients update', '400.0 kg')]
f = run_all(4, PLAN, ['GM-3308', '400.0 kg', '490'], extra={'before': {0: start, 1: cooked, 2: cured, 3: packed}, 'after': end},
            drag=no_typing(4, '392.0'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
