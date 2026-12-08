#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/cold-storage-inventory-management-software/test_card1.py. The sums are asserted in numbers_check.py
first, and the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 240 + 180 + 120 = 540, 160 + 80 + 180 + 120 = 540, on hand 552, 276, 120
from cs_tests import run_all, js


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Receiving', 'start: the receiving list, Open tab')
    t = pgt(pg)
    f.check('Open' in t and 'All' not in t.split(), 'start: opens on the Open tab, no All tab')
    f.check(not any(l[0] in t for l in N.LOTS) and 'RT-2208' not in t and 'Needed' not in t, 'start: nothing from inside the PO before Receive')


def opened(pg, f):
    f.check(txt(pg, ['r-o', 't-c', 't-l']) == '%d cs|%d|0' % (N.ORDERED, N.ORDERED), 'step 1: 240 + 180 + 120 = 540 cs, 0 lots yet')
    f.check(pgt(pg).count('Needed') == 9, 'step 1: lot, expiration and bin needed on all 3 lines')


def lots(pg, f):
    want = '|'.join('%d cs' % l[2] for l in N.LOTS) + '|%d cs' % sum(l[2] for l in N.LOTS)
    f.check(txt(pg, ['l-0', 'l-1', 'l-2', 'l-3', 'r-l']) == want, 'step 2: 160 + 80 + 180 + 120 = 540 cs (%s)' % want)
    f.check(txt(pg, ['x-0', 'x-1', 'x-2', 'x-3']) == '|'.join(l[3] for l in N.LOTS), 'step 2: each lot shows its expiration')
    f.check(txt(pg, ['t-l', 't-b']) == '4|0', 'step 2: 4 lots, no bins yet')


def bins(pg, f):
    t = pgt(pg)
    f.check(all(l[4] in t for l in N.LOTS) and 'Needed' not in t, 'step 3: one bin per lot, F1-03, F1-04, F1-07, F2-02')
    f.check(txt(pg, ['t-b']) == '4' and js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Review', 'step 3: review before the post')


def received(pg, f):
    f.check(txt(pg, ['oh-0', 'oh-1', 'oh-2', 'r-l']) == '%d|%d|%d|%d' % (tuple(N.ON_HAND_AFTER) + (N.ORDERED,)), 'step 4: on hand 552, 276, 120 and 540 received')
    t = pgt(pg)
    f.check(all(l[5] in t for l in N.LOTS) and 'Received' in t, 'step 4: labels LB-70311 to LB-70314 Received')


def end(pg, f):
    f.check(txt(pg, ['e-0', 'e-1', 'e-2', 'e-3']) == '|'.join(l[3] for l in N.LOTS), 'step 5: each label shows its expiration')


PLAN = [('Three lines, each needs a lot and a date', '540 cs'), ('Four lots, each with its expiration', 'TR-2610C'),
        ('Each lot gets its own bin', 'F2-02'), ('Received by lot, on hand updated', '552'),
        ('A label per lot with its expiration', 'LB-70314')]
f = run_all(1, PLAN, ['LB-70311', 'Sep 14, 2028'], extra={'before': {0: start, 1: opened, 2: lots, 3: bins, 4: received}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
