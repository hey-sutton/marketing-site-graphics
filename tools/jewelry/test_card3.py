#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/jewelry/test_card3.py. The brief's sums are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts 120.0 less 96.0 less 20.0 = 4.0 g, 3.3 percent)
from jewelry_tests import run_all, js, testlib, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.getElementById('pg').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Casting job', 'start: job J-3040')
    t = pgt(pg)
    f.check(not any(x in t for x in ('4.0 g', '3.3%', '96.0', 'SR-5001')), 'start: loss blank, no pieces or serials')
    f.check(js(pg, "return [].map.call(r.querySelectorAll('.sp,.vs .st'),function(e){return e.className}).join('|')").count('lk') == 3, 'start: casting open, later steps locked')
    readonly_start(pg, f, '20.0')


def returned(pg, f):
    t = pgt(pg)
    f.check('20.0 g' in t and '4.0 g' not in t, 'step 2: 20.0 g returned, loss not shown until the polish')


def lossd(pg, f):
    f.check(txt(pg, ['m-iss', 'm-fin', 'm-loss']) == '120.0 g|96.0 g|4.0 g', 'step 3: 120.0 g issued, 96.0 g in pieces, 4.0 g lost')
    f.check('3.3%' in pgt(pg) and txt(pg, ['m-over']).startswith('1.0 g over'), 'step 3: 3.3%, 1.0 g over the expected 3.0 g')


def end(pg, f):
    t = pgt(pg)
    f.check('SR-5001' in t and 'SR-5010' in t and '10 pieces' in t, 'step 4: 10 pieces in stock, SR-5001 to SR-5010')


PLAN = [('Cast, set, polish and finish', '10 rings'), ('Issued against returned', '20.0 g'),
        ('The loss behind the job', '4.0 g'), ('Finished pieces get serials', 'SR-5010')]
f = run_all(3, PLAN, ['SR-5001', 'SR-5010'], extra={'before': {0: start, 2: returned, 3: lossd}, 'after': end},
            drag=no_typing(3, '20.0'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
