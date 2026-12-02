#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/jewelry/test_card1.py. The brief's sums are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts 1,200.0 less 85.0 = 1,115.0 g and 2.40 less 0.40 = 2.00 ct)
from jewelry_tests import run_all, js, testlib, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.getElementById('pg').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Vault', 'start: the vault')
    t = pgt(pg)
    f.check('1,200.0 g' in t and 'D-2207' in t, 'start: the vault list with its balances')
    f.check(not any(x in t for x in ('1,115.0', '85.0 g', '2.00 ct', '0.40 ct')), 'start: no derived numbers, the bench is empty')
    readonly_start(pg, f, '85.0')


def opened(pg, f):
    f.check(txt(pg, ['l-v']) == '1,200.0 g', 'step 1: 1,200.0 g of 18 karat gold in the vault')


def issued(pg, f):
    f.check(txt(pg, ['l-v', 'b-g']) == '1,115.0 g|85.0 g', 'step 2: vault 1,115.0 g, Bench 2 85.0 g')


def lot(pg, f):
    f.check(txt(pg, ['s-n', 's-ct']) == '12|2.40 ct', 'step 3: lot D-2207 holds 12 stones, 2.40 ct')
    t = pgt(pg)
    f.check(all(x in t for x in ('0.20 ct', 'VS1', 'G')), 'step 3: 0.20 ct each, G color, VS1 clarity')


def end(pg, f):
    f.check(txt(pg, ['s-n', 's-ct']) == '10|2.00 ct', 'step 4: the lot keeps 10 stones, 2.00 ct')
    f.check('0.40 ct' in pgt(pg), 'step 4: 2 stones, 0.40 ct, issued to J-3040')


PLAN = [('Metal counted in grams', '1,200.0 g'), ('Issue to a bench by weight', '1,115.0 g'),
        ('Stones held as graded lots', 'VS1'), ('Every move leaves a record', '2.00 ct')]
f = run_all(1, PLAN, ['2.00 ct', '0.40 ct'], extra={'before': {0: start, 1: opened, 2: issued, 3: lot}, 'after': end},
            drag=no_typing(1, '85.0'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
