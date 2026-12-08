#!/usr/bin/env python3
"""Card 4 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/project-based-inventory-software/test_card4.py. The sums are asserted in numbers_check.py first, and
the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 4 + 3 = 7 ea, Truck 2 on hand 5, 3, 140 ft, 3 bag
from pbi_tests import run_all, js, readonly_start, no_typing


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Receiving', 'start: receiving, Without PO tab')
    t = pgt(pg)
    f.check(not any(x in t for x in ('CT-58114', 'PEX-12')), 'start: nothing from the counter ticket before Start Receipt')
    readonly_start(pg, f, 'Eastline Plumbing Supply')


def started(pg, f):
    t = pgt(pg)
    f.check('CT-58114' in t and all(x[0] in t for x in N.RCV) and 'No purchase order' in t, 'step 1: 4 lines from CT-58114, no PO')
    f.check(txt(pg, ['bn-0', 'bn-3']) == 'Receiving|Receiving', 'step 1: lines start in the warehouse receiving bin')


def ontruck(pg, f):
    f.check(txt(pg, ['bn-%d' % i for i in range(4)]) == '|'.join(['Truck 2'] * 4), 'step 2: all 4 lines to bin Truck 2')


def review(pg, f):
    f.check(txt(pg, ['rc-t']) == '%d ea' % N.RCV_EA, 'step 3: 7 ea of fittings and valves')
    f.check('$' not in js(pg, "return r.querySelector('.fwin').innerText"), 'step 3: no dollar value on the receipt')
    f.check(txt(pg, ['r2-%d' % i for i in range(4)]) == '|'.join('%d›%d' % (x[4], a) for x, a in zip(N.RCV, N.T2_AFTER)), 'step 3: Truck 2 before and after')


def received(pg, f):
    f.check(txt(pg, ['rd-t']) == '%d ea' % N.RCV_EA and 'Recorded' in pgt(pg), 'step 4: Recorded, 7 ea')


def end(pg, f):
    f.check(txt(pg, ['t2-n'] + ['t2-%d' % i for i in range(4)]) == '11|' + '|'.join('%d %s' % (a, x[2]) for x, a in zip(N.RCV, N.T2_AFTER)), 'step 5: Truck 2 holds 11 items, 5 ea, 3 ea, 140 ft, 3 bag')


PLAN = [('No PO, just the counter ticket', 'CT-58114'), ('Straight onto the truck', 'Truck 2'),
        ('What lands on the truck', 'No change'), ('Received on the truck', 'Recorded'),
        ('The truck stock is right', '140 ft')]
f = run_all(4, PLAN, ['140 ft', 'CT-58114'], extra={'before': {0: start, 1: started, 2: ontruck, 3: review, 4: received}, 'after': end},
            drag=no_typing(4, 'Eastline Plumbing Supply'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
