#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/project-based-inventory-software/test_card1.py. The sums are asserted in numbers_check.py first, and
the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 6 + 4 + 3 + 12 = 25 ea plus 50 ft, warehouse down and Truck 4 up per line
from pbi_tests import run_all, js


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Transfer orders', 'start: the transfer order list, Draft tab')
    t = pgt(pg)
    f.check('Draft' in t and 'All' not in t.split(), 'start: opens on the Draft tab, no All tab')
    f.check(not any(x in t for x in ('CAP-4545', 'Picked', 'A-07')), 'start: nothing from inside TO-1182 before it is opened')


def opened(pg, f):
    t = pgt(pg)
    f.check(all(x[0] in t for x in N.TO) and 'Truck 4' in t and 'Auto-receive' in t, 'step 1: 5 lines to bin Truck 4, Auto-receive')
    f.check(js(pg, "return r.querySelector('.fb input').value") == 'A-07', 'step 1: the scan field holds A-07')


def scanned(pg, f):
    f.check(txt(pg, ['pk-n']) == '1 of 5', 'step 2: 1 of 5 lines picked after the scan')


def picked(pg, f):
    f.check(txt(pg, ['pk-n', 'pk-u']) == '5 of 5|%d ea, %d ft' % (N.EA, N.FT), 'step 3: 5 of 5 lines, 25 ea and 50 ft')


def review(pg, f):
    f.check(txt(pg, ['rv-e', 'rv-f']) == '%d ea|%d ft' % (N.EA, N.FT), 'step 4: 25 ea and 50 ft leave Main shop')
    t = pgt(pg)
    f.check(all(('%d' % w) in t for w in N.WH_AFTER), 'step 4: warehouse after %s' % N.WH_AFTER)
    tr = txt(pg, ['r-t%d' % i for i in range(5)])
    f.check(tr == '|'.join('%d›%d' % (t5[5], a) for t5, a in zip(N.TO, N.TR_AFTER)), 'step 4: Truck 4 before and after (%s)' % tr)


def received(pg, f):
    f.check(txt(pg, ['rc-u']) == '%d ea, %d ft' % (N.EA, N.FT) and 'Received' in pgt(pg), 'step 5: TO-1182 Received, 25 ea and 50 ft')


def end(pg, f):
    f.check(txt(pg, ['t4-n'] + ['t4-%d' % i for i in range(5)]) == '8|' + '|'.join('%d %s' % (a, t[3]) for t, a in zip(N.TO, N.TR_AFTER)), 'step 6: Truck 4 holds 8 items, restocked 7, 4, 4, 16, 75 ft')


PLAN = [('A restock order for one truck', 'TO-1182'), ('Scan the bin, the line is picked', '1 of 5'),
        ('The rest of the truck list', '5 of 5'), ('See what moves before it posts', 'Truck 4'),
        ('Off the shelf, onto the truck', 'Received'), ('The truck is a bin you can see', '75 ft')]
f = run_all(1, PLAN, ['75 ft', 'Truck 4'], extra={'before': {0: start, 1: opened, 2: scanned, 3: picked, 4: review, 5: received}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
