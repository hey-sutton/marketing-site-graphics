#!/usr/bin/env python3
"""Card 4 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/medical-devices/test_card4.py. The brief's counts are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts 600 + 1,200 = 1,800, free 600, need 1,000, short 400, PO 400)
from meddev_tests import run_all, js, testlib, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.getElementById('pg').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Receiving', 'start: the receiving screen')
    t = pgt(pg)
    f.check('Nothing in hold' in t and txt(pg, ['s-oh', 's-hd']) == '600|0', 'start: stock A3 holds 600, HOLD-1 is empty')
    f.check(not any(x in t for x in ('1,800', 'Incoming inspection', 'Released by', 'short')), 'start: nothing derived from the receipt before Receive')
    readonly_start(pg, f, '1,200')


def held(pg, f):
    f.check(txt(pg, ['s-oh', 's-hd']) == '600|1,200', 'step 1: on hand 600, held 1,200')
    f.check('Awaiting inspection' in pgt(pg), 'step 1: the lot waits for inspection')


def released(pg, f):
    f.check(txt(pg, ['s-oh', 's-hd']) == '1,800|0', 'step 2: on hand 1,800 after release, nothing held')


def stock(pg, f):
    f.check(txt(pg, ['s-oh', 's-oo', 's-cm', 's-fr']) == '1,800|0|1,200|600', 'step 3: on hand 1,800, on order 0, committed 1,200, free 600')


def short(pg, f):
    f.check(txt(pg, ['b-need', 'b-free', 'b-short']) == '1,000|600|400', 'step 4: need 1,000, free 600, short 400')
    f.check(js(pg, "return r.querySelectorAll('.row.sh,.vr.sh').length") == 1, 'step 4: the shortage is one highlighted row')


def end(pg, f):
    f.check(txt(pg, ['po-q', 'po-amt', 'po-st']) == '400|$296.00|Awaiting approval', 'step 5: PO for 400, $296.00, awaiting approval')
    f.check(txt(pg, ['s-oo']) == '400', 'step 5: on order reads 400')


PLAN = [('Received parts go to hold', '1,200'), ('Release after inspection', '1,800'),
        ('On hand, on order and free', '600'), ('Spot the shortage first', '400'),
        ('A PO sent for approval', 'Awaiting approval')]
f = run_all(4, PLAN, ['$296.00', 'PO-2318'], extra={'before': {0: start, 1: held, 2: released, 3: stock, 4: short}, 'after': end},
            drag=no_typing(4, '1,200'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
