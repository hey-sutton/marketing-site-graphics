#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/lumber-inventory-software/test_card2.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 12% off prices, 948.00 + 816.64 + 1,460.00 + 237.60 = 3,462.24, 4,027.60, 565.36
from lumber_tests import run_all, js, readonly_start, no_typing


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Price lists', 'start: the price lists screen')
    t = pgt(pg)
    f.check(not any(x in t for x in ('Larkspur', 'Q-3318', money(N.PRICE['DL-2408']), '12%')), 'start: nothing from inside Framing Contractors before it is opened')
    readonly_start(pg, f, 'Framing Contractors')


def opened(pg, f):
    f.check(txt(pg, ['lp-%d' % i for i in range(5)]) == '|'.join(money(N.PRICE[s]) for s, _, _ in N.ITEMS), 'step 1: list prices 3.95, 12.76, 16.72, 36.50, 1.98')
    t = pgt(pg)
    f.check(js(pg, "return [].filter.call(r.querySelectorAll('#pg .ch'),function(c){return c.textContent==='Override'}).length") == 2 and '12% off' in t, 'step 1: two overrides, the rest 12% off')


def customers(pg, f):
    t = pgt(pg)
    f.check(all(c in t for c in N.CUSTOMERS) and 'Deck Builders' in t, 'step 2: 4 customers, one also on Deck Builders')


def quote(pg, f):
    f.check(txt(pg, ['a-%d' % i for i in range(4)] + ['q-t', 'q-d', 'q-s']) == '|'.join(money(a) for a in N.AMT + [N.TOTAL, N.DTOTAL, N.SAVED]), 'step 3: 948.00 + 816.64 + 1,460.00 + 237.60 = $3,462.24, $4,027.60, $565.36')


def order(pg, f):
    f.check(txt(pg, ['a-%d' % i for i in range(4)] + ['s-t']) == '|'.join(money(a) for a in N.AMT + [N.TOTAL]), 'step 4: the same amounts on SO-21470')
    t = pgt(pg)
    f.check('Unfulfilled' in t and 'Short' in t and 'In Stock' in t and '28 of 40' in t, 'step 4: Unfulfilled, PW-4812 Short (28 of 40)')


def end(pg, f):
    f.check(txt(pg, ['p-%d' % i for i in range(4)] + ['p-t']) == '|'.join(money(a) for a in N.AMT + [N.TOTAL]), 'step 5: the printed order at list prices, $3,462.24')
    f.check(money(N.SAVED) in pgt(pg), 'step 5: $565.36 below default')


PLAN = [('A price list for framing contractors', '$12.76'), ('Four customers on the list', 'Larkspur Framing Co'),
        ('The quote is priced from the list', money(N.TOTAL)), ('Same prices on the order', 'SO-21470'),
        ('The order prints at contractor prices', money(N.TOTAL))]
f = run_all(2, PLAN, [money(N.TOTAL), 'SO-21470'], extra={'before': {0: start, 1: opened, 2: customers, 3: quote, 4: order}, 'after': end},
            drag=no_typing(2, 'Framing Contractors'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
