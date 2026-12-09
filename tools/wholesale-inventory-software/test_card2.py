#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/wholesale-inventory-software/test_card2.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 150 - 10 - 20 = 120, 150 - 10 - 50 = 90, 36 - 6 - 40 = -10 sent as 0, 30 x $36.00 = $1,080.00
from wis_tests import run_all, js


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    f.check(scr(pg) == 'Sales orders', 'start: Sales, the orders list')
    t = pgt(pg)
    f.check(not any(x in t for x in ('Shopify', 'Storefront', money(N.LINE_TOT), 'Sent')), 'start: nothing about the store before the order is opened')


def order(pg, f):
    f.check(scr(pg) == 'Sales order' and txt(pg, ['q-0', 't-tot']) == '%d cs|%s' % (N.NEW_ORDER[1], money(N.LINE_TOT)), 'step 1: SO-10531, 30 cs, $1,080.00')
    f.check('Retail store' in pgt(pg), 'step 1: ships from the Retail store location')


def item(pg, f):
    s = N.STK[0]
    f.check(txt(pg, ['i-s', 'i-q', 'i-c', 'i-a', 'p-v']) == '%d cs|%d cs|%d cs|%d cs|%d cs' % (s[1], s[2], N.COMMIT2, N.AVAIL2, N.PUSH2), 'step 2: HP-8 150, 10, 50, available 90, sent 90')
    f.check(txt(pg, ['i-f']) == '150 - (10 + 50) = 90', 'step 2: the formula reads 150 - (10 + 50) = 90')
    t = pgt(pg)
    f.check('Sent to Shopify' in t and 'Storefront' in t, 'step 2: the sent number is labeled, location Storefront')
    f.check(N.AVAIL[0] == 120 and N.AVAIL[0] - N.AVAIL2 == N.NEW_ORDER[1], 'step 2: 120 before, 30 less after')


def items(pg, f):
    f.check(scr(pg) == 'Items', 'step 3: Inventory, Items')
    f.check(txt(pg, ['a-0', 'a-1', 'a-2']) == '%d|%d|%d' % (N.AVAIL2, N.AVAIL[1], N.AVAIL[2]), 'step 3: Available 90, 56, -10')
    f.check(txt(pg, ['s-0', 's-1', 's-2']) == '%d|%d|%d' % (N.PUSH2, N.PUSH[1], N.PUSH[2]), 'step 3: Sent 90, 56, 0')
    f.check(txt(pg, ['c-0']) == str(N.COMMIT2), 'step 3: HP-8 committed 50')


def end(pg, f):
    s = N.STK[2]
    f.check(txt(pg, ['i-s', 'i-q', 'i-c', 'i-a', 'p-v']) == '%d cs|%d cs|%d cs|%d cs|%d cs' % (s[1], s[2], s[3], N.AVAIL[2], N.PUSH[2]), 'step 4: MF-12 36, 6, 40, available -10, sent 0')
    f.check(txt(pg, ['i-f']) == '36 - (6 + 40) = -10', 'step 4: the formula reads 36 - (6 + 40) = -10')
    f.check('never sent' in pgt(pg), 'step 4: a negative number is never sent')


PLAN = [('A wholesale order for 30 cases', money(N.LINE_TOT)), ('The order took 30 cases', 'Sent to Shopify'),
        ('Every item, same rule', 'SB-32'), ('Oversold never goes negative', '-10')]
f = run_all(2, PLAN, ['-10', 'Storefront'], extra={'before': {0: start, 1: order, 2: item, 3: items}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
