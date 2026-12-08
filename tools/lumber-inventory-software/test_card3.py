#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/lumber-inventory-software/test_card3.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values. This card shows board feet (bf) on purchasing screens
only, so it scans with CARD3_CLAIMS, which bans the sales side instead."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 4,096 + 3,072 = 7,168 bf, $6,492.16, 16 bf = 1 pcs, 448 pcs, $14.08, 608 pcs
import lumber_tests
from lumber_tests import run_all, js, readonly_start, no_typing

lumber_tests.testlib.EXTRA_CLAIMS = lumber_tests.CARD3_CLAIMS


def money(x):
    return '${:,.2f}'.format(x)


def pcs(n):
    return '{:,} pcs'.format(n)


def bf(n):
    return '{:,} bf'.format(n)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Receiving', 'start: the receiving screen')
    t = pgt(pg)
    f.check(not any(x in t for x in ('OB-72210', '7,168', '6,492', '16 bf')), 'start: nothing from inside PO-5541 before it is opened')
    readonly_start(pg, f, 'PO-5541')


def opened(pg, f):
    f.check(txt(pg, ['p-q0', 'p-q1', 'p-a0', 'p-a1', 'p-bf', 'p-t']) == '|'.join([bf(4096), bf(3072), money(N.PO3_AMT[0]), money(N.PO3_AMT[1]), bf(N.PO3_BF), money(N.PO3_TOTAL)]),
            'step 1: 4,096 + 3,072 = 7,168 bf, 3,604.48 + 2,887.68 = $6,492.16')
    f.check(js(pg, "return r.querySelectorAll('#l-vi').length") == 1, 'step 1: the vendor item link on DL-2616')


def vendor(pg, f):
    f.check(txt(pg, ['v-cv', 'v-oh']) == '16 bf = 1 pcs|%s' % pcs(N.ON_HAND['DL-2616']), 'step 2: 16 bf = 1 pcs on the vendor item, 352 pcs on hand')


def receipt(pg, f):
    f.check(txt(pg, ['r-%d' % i for i in range(4)] + ['r-t', 'r-bf', 'r-n']) == '|'.join([pcs(b[3]) for b in N.B3] + [pcs(448), bf(N.PO3_BF), '0 of 4']),
            'step 3: 2,048 bf = 128 pcs, 1,536 bf = 96 pcs, 448 pcs from 7,168 bf')


def received(pg, f):
    f.check(txt(pg, ['r-n', 'r-l0', 'r-l1', 'r-oh0', 'r-oh1']) == '|'.join(['4 of 4', pcs(256), pcs(192), pcs(N.OH3['DL-2616']), pcs(N.OH3['DL-2812'])]),
            'step 4: 256 and 192 pcs received, on hand 608 and 256')
    t = pgt(pg)
    f.check('$14.08 / pcs' in t and '$15.04 / pcs' in t and all(b[5] in t for b in N.B3), 'step 4: a label per bundle, cost $14.08 and $15.04 per pcs')


def end(pg, f):
    f.check(txt(pg, ['i-%d' % i for i in range(5)] + ['i-oh']) == '|'.join([pcs(x[1]) for x in N.DL2616_LABELS] + [pcs(N.OH3['DL-2616'])]), 'step 5: 96 + 128 + 128 + 128 + 128 = 608 pcs')
    t = pgt(pg)
    f.check(t.index('LB-39990') < t.index('LB-40231'), 'step 5: oldest label first')


PLAN = [('Bought in board feet', money(N.PO3_TOTAL)), ('The vendor item holds the conversion', '16 bf = 1 pcs'),
        ('Received as pieces', '2,048 bf'), ('Stock in pcs, cost per piece', '$14.08 / pcs'),
        ('On hand in one unit', pcs(608))]
f = run_all(3, PLAN, [pcs(608), 'LB-40232'], extra={'before': {0: start, 1: opened, 2: vendor, 3: receipt, 4: received}, 'after': end},
            drag=no_typing(3, 'PO-5541'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
