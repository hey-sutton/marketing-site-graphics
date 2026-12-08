#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/industrial-distributor-inventory-software/test_card2.py. The sums are asserted in numbers_check.py
first, and the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 12.30 + 7.70 + 2.30 = 22.30, 147.60 + 92.40 + 27.60 = 267.60, 22 + 14 = 36 ft, 214, 156, 40
from ids_tests import run_all, js


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Sales order', 'start: sales order SO-20631')
    t = pgt(pg)
    f.check('No Stock' in t and not any(x in t for x in ('MO-1187', money(N.ROLLED), 'LB-60412', 'RL-2207')), 'start: the assembly line is No Stock, nothing from the MO yet')
    f.check(txt(pg, ['s-u', 's-t']) == '18|' + money(sum(q * p for _, q, p in N.SO2)), 'start: 12 + 6 = 18 units, $668.40')


def made(pg, f):
    f.check(txt(pg, ['n-0', 'n-1', 'n-2']) == '%d ft|%d ea|%d ea' % tuple(N.NEED), 'step 1: needs 36 ft, 24 ea, 24 ea for 12')
    f.check('Not Started' in pgt(pg) and 'In Stock' in pgt(pg), 'step 1: MO-1187 Not Started, components In Stock')


def bom(pg, f):
    f.check(txt(pg, ['b-x0', 'b-x1', 'b-x2', 'b-per', 'b-12']) == '|'.join(money(x) for x in N.PER + [N.ROLLED, sum(N.MAT)]),
            'step 2: 12.30 + 7.70 + 2.30 = $22.30, $267.60 for 12')
    f.check('v2' in pgt(pg) and 'Default' in pgt(pg), 'step 2: BOM v2, Default')


def work(pg, f):
    f.check(txt(pg, ['w-0', 'w-1', 'w-h']) == '%d ft|%d ft|%d ft' % (N.TAKE[0], N.TAKE[1], N.NEED[0]), 'step 3: reels 22 + 14 = 36 ft, oldest first')
    t = pgt(pg)
    f.check(t.index('RL-2207') < t.index('RL-2241') and 'In Progress' in t, 'step 3: RL-2207 (Oct 14) before RL-2241 (Nov 3), In Progress')


def review(pg, f):
    f.check(txt(pg, ['r-0', 'r-1', 'r-2', 'r-3', 'r-tt', 'r-e', 'r-o']) == '|'.join([money(N.TAKE[0] * N.BOM[0][3]), money(N.TAKE[1] * N.BOM[0][3]), money(N.MAT[1]), money(N.MAT[2]), money(sum(N.MAT)), money(N.ROLLED), '12 ea']),
            'step 4: 90.20 + 57.40 + 92.40 + 27.60 = $267.60 consumed, $22.30 each, 12 ea created')
    f.check('LB-60412' in pgt(pg) and 'S-04' in pgt(pg), 'step 4: label LB-60412 in S-04')


def end(pg, f):
    f.check(txt(pg, ['d-q', 'd-0', 'd-1', 'd-2']) == '12|%d ft|%d ea|%d ea' % tuple(N.AFTER), 'step 5: 12 made; hose 214 ft, fittings 156, ferrules 40')
    f.check('Completed' in pgt(pg), 'step 5: MO-1187 Completed')


assert N.TAKE[0] * N.BOM[0][3] + N.TAKE[1] * N.BOM[0][3] == N.MAT[0]   # 90.20 + 57.40 = 147.60
PLAN = [('The order line becomes an MO', 'MO-1187'), ('Built from a versioned BOM', money(N.ROLLED)),
        ('Components picked oldest first', 'RL-2207'), ('Review before it posts', money(sum(N.MAT))),
        ('Built, labeled, ready to ship', 'Completed')]
f = run_all(2, PLAN, ['Completed', 'S-04'], extra={'before': {0: start, 1: made, 2: bom, 3: work, 4: review}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
