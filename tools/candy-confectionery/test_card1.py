#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/candy-confectionery/test_card1.py. The brief's sums are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts 79900, 38500, 239700, 262200, 874)
from candy_tests import run_all, js, testlib, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'BOM tree', 'start: the BOM tree')
    t = js(pg, "return r.getElementById('pg').innerText")
    f.check('$' not in t, 'start: quantities only, no cost')
    f.check(all(x in t for x in ('100.0 kg', '45.0 kg', '55.0 kg')), 'start: the tree at the 100.0 kg base (shell 45.0, ganache 55.0)')
    f.check('135.0' not in t and '165.0' not in t, 'start: nothing scaled yet')
    readonly_start(pg, f, '300.0')


def opened(pg, f):
    start(pg, f)


def scaled(pg, f):
    t = testlib.win_text(pg)
    f.check(all(x in t for x in ('20.0 kg', '30.0 kg', '5.0 kg')), 'step 1: ganache BOM cream 20.0, chocolate 30.0, flavor 5.0 kg')
    f.check('$' not in js(pg, "return r.getElementById('pg').innerText"), 'step 1: still no cost before the batch is scaled')


def priced(pg, f):
    f.check(txt(pg, ['p-sh', 'p-gn', 'p-bt', 'p-kg']) == '$1,242.00|$1,155.00|$2,397.00|$7.99', 'step 2: shell $1,242.00 + ganache $1,155.00 = $2,397.00, $7.99 per kg')
    f.check(txt(pg, ['t-g0', 't-g1', 't-g2']) == '$186.00|$828.00|$141.00', 'step 2: cream $186.00, chocolate $828.00, flavor $141.00')
    t = testlib.win_text(pg)
    f.check(all(x in t for x in ('135.0 kg', '165.0 kg', '60.0 kg', '90.0 kg', '15.0 kg', '300.0 kg')), 'step 2: every quantity x3: 135.0, 165.0, 60.0, 90.0, 15.0 kg')


def raised(pg, f):
    f.check(txt(pg, ['p-cp', 'p-dl', 'p-sh', 'p-gn', 'p-bt', 'p-kg']) == '$10.20|+$225.00|$1,377.00|$1,245.00|$2,622.00|$8.74', 'step 3: chocolate $10.20, +$225.00 on 225.0 kg, batch $2,622.00, $8.74 per kg')


def end(pg, f):
    t = testlib.win_text(pg)
    f.check('v5 current' in t and 'v4' in t and 'v3' in t, 'step 4: v5 current, v4 kept in the history')


PLAN = [('Every layer is its own BOM', 'GN-07'), ('Scale from sample to kettle', '$2,397.00'),
        ('Cost follows the cocoa price', '$2,622.00'), ('Old versions stay on file', 'v5 current')]
f = run_all(1, PLAN, ['$2,622.00', '$8.74', 'v5 current'], extra={'before': {0: opened, 1: scaled, 2: priced, 3: raised}, 'after': end},
            drag=no_typing(1, '300.0'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
