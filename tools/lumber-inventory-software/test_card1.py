#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/lumber-inventory-software/test_card1.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 832 + 384 = 1,216, six bundles = 1,088, 624 + 256 = 880, 128 open, 1,144 and 352 on hand
from lumber_tests import run_all, js, readonly_start, no_typing


def pcs(n):
    return '{:,} pcs'.format(n)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Receiving', 'start: the receiving screen')
    t = pgt(pg)
    f.check(not any(x in t for x in ('OB-71842', 'LB-40211', '1,216', '1,088', 'RT-1193')), 'start: nothing from inside PO-5530 before it is opened')
    readonly_start(pg, f, 'PO-5530')


def opened(pg, f):
    f.check(txt(pg, ['t-o', 't-r', 't-op', 't-b']) == '%s|0 pcs|%s|0 of 6' % (pcs(N.ORDERED), pcs(N.ORDERED)), 'step 1: 1,216 pcs ordered, 0 received, 0 of 6 bundles')
    f.check(txt(pg, ['oh-0', 'oh-1']) == '%s|%s' % (pcs(N.PO[0][3]), pcs(N.PO[1][3])), 'step 1: on hand 312 and 96 before the truck')
    t = pgt(pg)
    f.check(all(b[0] in t for b in N.BUNDLES) and t.count('On the truck') == 5, 'step 1: six bundle tags as receipt lines')


def dialog(pg, f):
    b = N.BUNDLES[0]
    f.check(txt(pg, ['d-q', 'd-l', 'd-b']) == '%s|%s|%s' % (pcs(b[2]), b[0], b[3]), 'step 2: 208 pcs, lot OB-71842, Bay A3')
    t = pgt(pg)
    f.check('LB-39977' in t and 'LB-39981' in t and t.index('LB-39977') < t.index('LB-39981'), 'step 2: DL-2408 already in the yard, oldest first')


def first(pg, f):
    f.check(txt(pg, ['t-r', 't-b', 'oh-0']) == '%s|1 of 6|%s' % (pcs(N.FIRST), pcs(N.PO[0][3] + N.FIRST)), 'step 3: 208 received, 1 of 6, DL-2408 on hand 520')
    t = pgt(pg)
    f.check('LB-40211' in t and 'LB-40212' not in t and '624 pcs open' in t and 'Partially Received' not in t, 'step 3: label LB-40211 only, 624 pcs open on DL-2408, no inferred PO status chip')


def end(pg, f):
    f.check(txt(pg, ['lb-%d' % i for i in range(6)] + ['lb-t']) == '|'.join(pcs(b[2]) for b in N.BUNDLES) + '|' + pcs(N.ON_TRUCK), 'step 5: 208 + 208 + 208 + 208 + 128 + 128 = 1,088 pcs')
    t = pgt(pg)
    f.check(all(b[4] in t for b in N.BUNDLES) and all(b[0] in t for b in N.BUNDLES), 'step 5: six labels, each with its own mill tag')
    f.check(pcs(N.OPEN) in t, 'step 5: 128 pcs still open on the PO')


def all_in(pg, f):
    f.check(txt(pg, ['t-r', 't-op', 't-b', 'rv-0', 'rv-1', 'oh-0', 'oh-1']) == '|'.join([pcs(N.ON_TRUCK), pcs(N.OPEN), '6 of 6', pcs(N.RCV['DL-2408']), pcs(N.RCV['DL-2616']), pcs(N.ON_HAND['DL-2408']), pcs(N.ON_HAND['DL-2616'])]),
            'step 4: 1,088 received, 128 open, 832 and 256, on hand 1,144 and 352')
    t = pgt(pg)
    f.check(all(b[4] in t for b in N.BUNDLES) and 'On the truck' not in t, 'step 4: every bundle has its own label')
    f.check(pcs(N.OPEN) + ' open' in t and 'Partially Received' not in t, 'step 4: DL-2616 shows 128 pcs open, no inferred PO status chip')


PLAN = [('A truck from the mill, six bundles', 'OB-71902'), ('Receive the first bundle', 'OB-71842'),
        ('One bundle, one label', 'LB-40211'), ('Every bundle keeps its own tag', pcs(N.ON_TRUCK)),
        ('A label for each bundle', 'LB-40216')]
f = run_all(1, PLAN, [pcs(N.ON_TRUCK), 'LB-40216'], extra={'before': {0: start, 1: opened, 2: dialog, 3: first, 4: all_in}, 'after': end},
            drag=no_typing(1, 'PO-5530'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
