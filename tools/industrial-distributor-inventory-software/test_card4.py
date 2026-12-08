#!/usr/bin/env python3
"""Card 4 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/industrial-distributor-inventory-software/test_card4.py. The sums are asserted in numbers_check.py
first, and the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 921.60 + 174.00 = 1,095.60, 24 + 8 = 32, 24 + 16 + 20 = 60, 60 - 24 = 36
from ids_tests import run_all, js


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Orders', 'start: the orders list, Unfulfilled tab')
    t = pgt(pg)
    f.check('Unfulfilled' in t and 'All' not in t.split() and not any(x in t for x in ('LB-51102', 'Reserved')), 'start: Unfulfilled tab, nothing reserved shown')


def opened(pg, f):
    f.check(txt(pg, ['s-u', 's-t', 's-r']) == '%d|%s|0' % (sum(q for _, q, _ in N.SO4), money(sum(q * p for _, q, p in N.SO4))), 'step 1: 32 units, $1,095.60, 0 reserved')


def labels(pg, f):
    f.check(txt(pg, ['r-q', 'r-oh']) == '0 of 24|%d' % N.PB_ON_HAND, 'step 2: 0 of 24 reserved, 60 on hand')
    t = pgt(pg)
    f.check(all(l[0] in t for l in N.PB_LABELS), 'step 2: the three labels')


def added(pg, f):
    f.check(txt(pg, ['r-q']) == '%d of 24' % N.RESERVED, 'step 3: 24 of 24 from LB-51102')


def reserved(pg, f):
    f.check(txt(pg, ['s-r']) == str(N.RESERVED) and '24, LB-51102' in pgt(pg), 'step 4: the line shows 24 reserved on LB-51102')


def end(pg, f):
    f.check(txt(pg, ['i-oh', 'i-rs', 'i-av', 'i-lt']) == '%d|%d|%d|%d' % (N.PB_ON_HAND, N.RESERVED, N.PB_ON_HAND - N.RESERVED, N.PB_ON_HAND), 'step 5: 60 on hand, 24 reserved, 36 available')


PLAN = [('A job that ships in two weeks', money(sum(q * p for _, q, p in N.SO4))), ('Choose the stock to set aside', 'LB-51240'),
        ('One label covers the line', '24 of 24'), ('Set aside for the job', 'LB-51102'),
        ('The rest stays free to sell', '36')]
f = run_all(4, PLAN, ['36', 'SO-20655'], extra={'before': {0: start, 1: opened, 2: labels, 3: added, 4: reserved}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
