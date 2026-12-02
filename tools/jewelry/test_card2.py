#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/jewelry/test_card2.py. The brief's sums are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts $1,911.10, $1,951.90, $688.90 and $648.10)
from jewelry_tests import run_all, js, testlib, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.getElementById('pg').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Costed BOM', 'start: the costed BOM')
    f.check(txt(pg, ['b-rate', 'b-au', 'b-tot']) == '$62.00 per g|$421.60|$1,911.10', 'start: gold at $62.00 per g, $421.60, total $1,911.10')
    t = pgt(pg)
    f.check(all(x in t for x in ('$1,150.00', '$144.00', '$38.00', '$157.50')), 'start: stone $1,150.00, side stones $144.00, setting $38.00, labor $157.50')
    f.check(not any(x in t for x in ('$688.90', '$648.10', '%', '$1,951.90')), 'start: no margin and nothing at the new price')
    readonly_start(pg, f, '$68.00')


def updated(pg, f):
    f.check(txt(pg, ['b-rate', 'b-au', 'b-tot']) == '$68.00 per g|$462.40|$1,951.90', 'step 2: gold $462.40, total $1,951.90')
    if js(pg, "return !!r.getElementById('p-dl')"):
        f.check(txt(pg, ['p-dl']) == '+$40.80', 'step 2: gold line up $40.80')


def margin(pg, f):
    f.check(txt(pg, ['m-now', 'm-pct']) == '$648.10|24.9%', 'step 3: margin $648.10, 24.9%')
    if js(pg, "return !!r.getElementById('m-old')"):
        f.check(txt(pg, ['m-old']) == '$688.90, 26.5%', 'step 3: $688.90, 26.5% at the quoted price')


def end(pg, f):
    t = pgt(pg)
    f.check('Rev B' in t and 'Quote Q-208' in t, 'step 4: Rev B saved, quote Q-208 kept on file')


PLAN = [('A piece costed line by line', '$1,911.10'), ('Cost moves with the metal price', '$1,951.90'),
        ('Margin against the quote', '$648.10'), ('The original quote stays on file', 'Rev B')]
f = run_all(2, PLAN, ['Rev B', 'Q-208', '$648.10'], extra={'before': {0: start, 2: updated, 3: margin}, 'after': end},
            drag=no_typing(2, '$68.00'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
