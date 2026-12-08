#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/cold-storage-inventory-management-software/test_card2.py. The sums are asserted in numbers_check.py
first, and the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 48 + 64 + 30 = 142, 45 + 64 + 32 = 141, variance -3, 0, +2, on hand 385 and 212
from cs_tests import run_all, js, readonly_start, no_typing


def sg(n):
    return ('+' if n > 0 else '') + str(n)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Adjust', 'start: Adjust, bin field')
    t = pgt(pg)
    f.check(not any(b[0] in t for b in N.BIN) and str(N.SYSTEM) not in t, 'start: nothing from bin F3-04 before Load Bin')
    readonly_start(pg, f, 'F3-04')


def loaded(pg, f):
    f.check(txt(pg, ['t-sys', 't-cnt']) == '%d|0' % N.SYSTEM, 'step 1: system 48 + 64 + 30 = 142 cs, nothing counted yet')
    t = pgt(pg)
    f.check(all(b[2] in t for b in N.BIN), 'step 1: each label shows its lot')


def counted(pg, f):
    f.check(txt(pg, ['t-cnt', 't-var', 'v-0', 'v-1', 'v-2']) == '%d|%s|%s' % (N.COUNTED, sg(N.COUNTED - N.SYSTEM), '|'.join(sg(v) for v in N.VAR)),
            'step 2: counted 45 + 64 + 32 = 141, variance -3, 0, +2, net -1')


def review(pg, f):
    t = pgt(pg)
    f.check('Needed' in t and 'Apply' not in t, 'step 3: a reason is needed before Apply shows')
    f.check('LB-68120' in t and 'LB-68311' in t, 'step 3: the 2 labels that are off')


def reason(pg, f):
    t = pgt(pg)
    f.check('388 to 385' in t and '210 to 212' in t and 'Apply (2)' in t, 'step 4: Cycle Count, CT-40 388 to 385, FF-30 210 to 212')


def end(pg, f):
    f.check(txt(pg, ['oh-ct', 'oh-ff', 'bn', 'nt']) == '%d|%d|%d|%s' % (N.ITEM_ON_HAND['CT-40'] + N.VAR[0], N.ITEM_ON_HAND['FF-30'] + N.VAR[2], N.COUNTED, sg(sum(N.VAR))),
            'step 5: on hand 385 and 212, bin 141, net -1')
    t = pgt(pg)
    f.check(t.count('Cycle Count') >= 3 and 'Damaged' in t and 'never deleted' in t, 'step 5: the ledger keeps every entry')


PLAN = [('Three labels in the bin, 142 cases', '142'), ('Two labels are off', '141'),
        ('Nothing posts without a review', 'LB-68311'), ('Reason coded before anything posts', '385'),
        ('Every correction stays in the ledger', 'Recorded')]
f = run_all(2, PLAN, ['385', '212', 'F3-04'], extra={'before': {0: start, 1: loaded, 2: counted, 3: review, 4: reason}, 'after': end},
            drag=no_typing(2, 'F3-04'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
