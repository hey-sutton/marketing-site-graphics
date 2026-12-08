#!/usr/bin/env python3
"""Card 4 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/cold-storage-inventory-management-software/test_card4.py. The sums are asserted in numbers_check.py
first, and the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 60 + 50 + 40 = 150, 22 + 38 = 60, 22 + 38 + 50 + 40 = 150, 60 + 90 = 150
from cs_tests import run_all, js


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Shipments', 'start: Shipments, To Fulfill tab')
    t = pgt(pg)
    f.check('To Fulfill' in t and 'All' not in t.split(), 'start: opens on the To Fulfill tab, no All tab')
    f.check(not any(p[1] in t for p in N.PICKS) and 'SHP-7720' not in t, 'start: nothing from inside the order before Fulfill')


def opened(pg, f):
    f.check(txt(pg, ['s-c', 'p-t']) == '%d|0' % N.SO_CS, 'step 1: 60 + 50 + 40 = 150 cs, nothing picked yet')
    t = pgt(pg)
    f.check(t.index('OP-0917') < t.index('OP-1022'), 'step 1: CT-40 oldest lot first, OP-0917 before OP-1022')


def lots(pg, f):
    f.check(txt(pg, ['tk-0', 'tk-1', 'tk-2', 'lf-0', 'lf-1', 'ct-t']) == '22|38|0|0|7|60', 'step 2: take 22 + 38 = 60, 7 left in OP-1022')
    t = pgt(pg)
    f.check(t.index('Sep 17') < t.index('Oct 22') < t.index('Dec 4'), 'step 2: lots by received date, oldest first')


def picked(pg, f):
    f.check(txt(pg, ['p-t']) == str(sum(p[4] for p in N.PICKS)) and pgt(pg).count('Picked') >= 4, 'step 3: 22 + 38 + 50 + 40 = 150 picked')


def packed(pg, f):
    f.check(txt(pg, ['pl-0', 'pl-1', 'pl-t']) == '%d|%d|%d' % (N.PAL_CS[0], N.PAL_CS[1], N.SO_CS), 'step 4: pallets 60 + 90 = 150')


def end(pg, f):
    f.check(txt(pg, ['b-p', 'b-c']) == '2|%d' % N.SO_CS, 'step 5: bill of lading, 2 pallets, 150 cs')
    t = pgt(pg)
    f.check('Bill of Lading' in t and 'Awaiting Pickup' in t and 'Fulfilled' in t, 'step 5: SHP-7720 Awaiting Pickup, SO-5531 Fulfilled')
    f.check(all(p[1] in t for p in N.PICKS), 'step 5: the lots are on the bill of lading')


PLAN = [('The pick is prefilled oldest first', 'OP-0917'), ('The oldest lot is emptied first', 'OP-1022'),
        ('Four picks, 150 cases', 'Picked'), ('Two pallets, lots kept on each', 'PLT-2'),
        ('Bill of lading for two pallets', 'SHP-7720')]
f = run_all(4, PLAN, ['150', 'Bill of Lading'], extra={'before': {0: start, 1: opened, 2: lots, 3: picked, 4: packed}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
