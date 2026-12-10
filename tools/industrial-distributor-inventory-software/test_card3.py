#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/industrial-distributor-inventory-software/test_card3.py. The sums are asserted in numbers_check.py first,
and the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 38.00 / 100 = 0.38, 1,200 x 0.32 = 384.00, 2,000 x 0.26 = 520.00, 620.00 = 520.00 + 100.00
from ids_tests import run_all, js


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    f.check(scr(pg) == 'Quote', 'start: the quote QT-3318')
    t = pgt(pg)
    f.check(txt(pg, ['q-f', 'u-1', 'a-1', 'a-2', 't-tot']) == '100|%s|%s|%s|%s' % (money(N.HCS_DEFAULT), money(100 * N.HCS_DEFAULT), money(N.WSH_AMT), money(100 * N.HCS_DEFAULT + N.WSH_AMT)), 'start: 100 x 0.42 = $42.00, washers $100.00, quote $142.00')
    f.check('Open' in t and 'Break 1' not in t and 'SO-30431' not in t and 'Closed Won' not in t, 'start: Open quote, switch off, no break rows, no order yet')


def brk(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['q-f', 'u-1', 'a-1', 't-tot']) == '100|%s|%s|%s' % (money(N.U3[0]), money(N.L3[0]), money(N.T3[0])), 'step 1: unit price $0.38, total $38.00, quote $138.00')
    f.check(all(money(t_ / q) in t and money(t_) in t for q, t_ in N.BRK) and 'Add / edit breaks' in t and 'auto-filled from price breaks' in t.lower(), 'step 1: the three breaks with unit price and total, Add / edit breaks')


def q2(pg, f):
    f.check(txt(pg, ['q-f', 'u-1', 'a-1', 't-tot']) == '1,200|%s|%s|%s' % (money(N.U3[1]), money(N.L3[1]), money(N.T3[1])), 'step 2: 1,200 at $0.32 = $384.00, quote $484.00')


def q3(pg, f):
    f.check(txt(pg, ['q-f', 'u-1', 'a-1', 't-tot']) == '2,000|%s|%s|%s' % (money(N.U3[2]), money(N.L3[2]), money(N.T3[2])), 'step 3: 2,000 at $0.26 = $520.00, quote $620.00')
    f.check('Convert to Sales Order' in pgt(pg), 'step 3: the quote menu has Convert to Sales Order')


def conv(pg, f):
    t = pgt(pg)
    f.check('Closed Won' in t and 'SO-30431' in t and 'Draft' in t and 'successfully converted to a sales order' in t and 'View SO' in t, 'step 4: QT-3318 Closed Won, SO-30431 Draft, success message')
    f.check(txt(pg, ['t-tot']) == money(N.T3[2]), 'step 4: the quote total stays $620.00')


def end(pg, f):
    f.check(scr(pg) == 'Sales order' and txt(pg, ['q-1', 'u-1', 'a-1', 'q-2', 'a-2', 't-u', 't-tot']) == '|'.join(['2,000', money(N.U3[2]), money(N.L3[2]), '2,000', money(N.WSH_AMT), '{:,}'.format(N.UNITS3), money(N.T3[2])]),
            'step 5: SO-30431, 2,000 at $0.26 = $520.00, washers $100.00, 4,000 units, $620.00')
    t = pgt(pg)
    f.check('Draft' in t and all(money(t_) in t for _, t_ in N.BRK), 'step 5: a Draft order with the same three break rows')


PLAN = [('The item\'s break table appears on the line', money(N.U3[0])), ('More units, a lower price', money(N.L3[1])),
        ('The top break applies', money(N.L3[2])), ('The quote becomes an order', 'SO-30431'),
        ('The break price carries over', money(N.T3[2]))]
f = run_all(3, PLAN, ['SO-30431', money(N.T3[2]), '4,000'], extra={'before': {0: start, 1: brk, 2: q2, 3: q3, 4: conv}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
