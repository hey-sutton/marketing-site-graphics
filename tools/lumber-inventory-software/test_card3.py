#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/lumber-inventory-software/test_card3.py. The sums are asserted in numbers_check.py first. This card
shows board feet (bf) on purchasing screens only, so it scans with CARD3_CLAIMS, which bans the sales side instead."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 20 and 32 bf per piece, 100 and 50 pcs, $14.40 and $25.92 a piece
import lumber_tests
from lumber_tests import run_all, js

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


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    f.check(scr(pg) == 'Receiving', 'start: Purchasing, the Receiving list')
    t = pgt(pg)
    f.check('RCV-2051' in t and 'PO-6144' in t and 'Harlan Creek Mill' in t and 'Shipped' in t, 'start: the ticket row')
    f.check(not any(x in t for x in ('HC-5521', '50231', '6,000', 'Label')), 'start: nothing from inside the ticket')


def ticket(pg, f):
    c = N.C3
    f.check(scr(pg) == 'Receipt' and txt(pg, ['pr-0', 'pr-1']) == '0 of %s|0 of %s' % (bf(c[0][6]), bf(c[1][6])), 'step 1: 0 of 6,000 bf and 0 of 6,400 bf')
    t = pgt(pg)
    f.check('HC-2102' in t and 'HC-2124' in t and 'Vendor SKU' in t, 'step 1: vendor SKUs')


def dlg(i):
    def chk(pg, f):
        c = N.C3[i]
        f.check(txt(pg, ['d-q', 'd-s', 'd-h', 'd-l', 'd-b']) == '%s|%s|%d bf = 1 pcs|%s|%s' % (bf(c[8]), pcs(N.C3_PCS[i]), N.C3_BFPC[i], c[9], c[10]),
                'step %d: %s, %s, %d bf = 1 pcs, lot %s, %s' % (2 + 2 * i, bf(c[8]), pcs(N.C3_PCS[i]), N.C3_BFPC[i], c[9], c[10]))
        t = pgt(pg)
        f.check('Purchase UOM' in t and 'Stock UOM' in t and 'Expected: %s' % bf(c[6]) in t, 'step %d: Purchase UOM, Stock UOM, Expected' % (2 + 2 * i))
    return chk


def lab1(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['pr-0', 'pr-1']) == '%s of %s|0 of %s' % ('{:,}'.format(N.C3[0][8]), bf(N.C3[0][6]), bf(N.C3[1][6])), 'step 3: 2,000 of 6,000 bf')
    f.check('Label #50231' in t and pcs(N.C3_PCS[0]) in t and '50232' not in t, 'step 3: label 50231 counts 100 pcs')


def lab2(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['pr-0', 'pr-1']) == '%s of %s|%s of %s' % ('{:,}'.format(N.C3[0][8]), bf(N.C3[0][6]), '{:,}'.format(N.C3[1][8]), bf(N.C3[1][6])), 'step 5: 2,000 of 6,000 bf and 1,600 of 6,400 bf')
    f.check('Label #50232' in t and pcs(N.C3_PCS[1]) in t, 'step 5: label 50232 counts 50 pcs')


def end(pg, f):
    f.check(scr(pg) == 'Inventory labels' and txt(pg, ['il-q0', 'il-q1', 'il-c0', 'il-c1']) == '%s|%s|%s|%s' % (pcs(N.C3_PCS[0]), pcs(N.C3_PCS[1]), money(N.C3_COST[0]), money(N.C3_COST[1])),
            'end: 100 pcs at $14.40 and 50 pcs at $25.92')
    t = pgt(pg)
    f.check('Qty in stock' in t and 'Cost per UoM' in t and '50231' in t and '50232' in t and ' bf' not in t, 'end: Qty in stock and Cost per UoM, stock in pieces only')


PLAN = [('Ordered in board feet', 'HC-2124'), ('Type board feet, stock shows pieces', '20 bf = 1 pcs'),
        ('The label counts pieces', 'Label #50231'), ('Another size, another conversion', '32 bf = 1 pcs'),
        ('Both lines received in pieces', 'Label #50232'), ('Stock in pieces, cost per piece', money(N.C3_COST[1]))]
f = run_all(3, PLAN, [money(N.C3_COST[0]), money(N.C3_COST[1]), pcs(100), pcs(50)],
            extra={'before': {0: start, 1: ticket, 2: dlg(0), 3: lab1, 4: dlg(1), 5: lab2}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
