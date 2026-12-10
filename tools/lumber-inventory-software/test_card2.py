#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/lumber-inventory-software/test_card2.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 10% off 11.40, 15.60, 9.20, OSB-716 override 12.25, lines and the total $4,181.44
from lumber_tests import run_all, js


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


SK = [s for s, *_ in N.C2_ITEMS]


def start(pg, f):
    f.check(scr(pg) == 'Price lists', 'start: Sales, Price lists')
    t = pgt(pg)
    f.check(all(x in t for x in ('Name', 'Status', 'Item Count', 'Customer Count')) and all(l[0] in t for l in N.C2_LISTS[:3]), 'start: the price lists table with Trade framers, Deck builders and Remodelers')
    f.check(not any(x in t for x in ('10.26', 'Q-1087', 'Pinecrest', 'SO-30412')), 'start: nothing from inside a list')


def items(pg, f):
    f.check(scr(pg) == 'Price list' and txt(pg, ['e-0', 'e-1', 'e-2', 'e-3']) == '|'.join(money(N.C2_PRICE[s]) for s in SK), 'step 1: updated prices $10.26, $14.04, $12.25 and $8.28')
    t = pgt(pg)
    f.check(all(money(d) in t for _, _, d, _o in N.C2_ITEMS) and txt(pg, ['a-v']) == '10' and 'Discount' in t and 'Percent' in t, 'step 1: default prices and Adjust all Discount, Percent, 10')
    f.check('Manual override' in t, 'step 1: OSB-716 is marked as a manual override')


def customers(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Price list customers' and all(c in t for c in N.C2_CUSTOMERS) and 'Add customers' in t, 'step 2: the three customers and Add customers')


def quotes(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Quotes' and 'Q-1087' in t and 'Pinecrest Framing' in t and 'Sent' in t and money(N.C2_TOTAL) in t, 'step 3: Q-1087, Pinecrest Framing, Sent, $4,181.44')


def quote(pg, f):
    f.check(scr(pg) == 'Quote' and txt(pg, ['u-0', 'u-1', 'u-2', 'u-3']) == '|'.join(money(N.C2_PRICE[s]) for s in SK), 'step 4: unit prices from the list')
    f.check(txt(pg, ['q-0', 'q-1', 'q-2', 'q-3', 't-u', 't-tot']) == '180 pcs|96 pcs|40 ea|60 pcs|%d|%s' % (sum(q for _, q, _ in N.C2_Q), money(N.C2_TOTAL)), 'step 4: 180, 96, 40 and 60, 376 in all, $4,181.44')
    t = pgt(pg)
    f.check('Trade framers' in t and 'Show price breaks' in t and 'Convert to Sales Order' in t, 'step 4: price list applied, price breaks off, Convert to Sales Order')


def end(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Sales order' and 'SO-30412' in t and 'Draft' in t and 'Closed Won' in t, 'step 5: SO-30412 is a Draft, the quote is Closed Won')
    f.check(txt(pg, ['u-0', 'u-1', 'u-2', 'u-3', 't-tot']) == '|'.join([money(N.C2_PRICE[s]) for s in SK] + [money(N.C2_TOTAL)]), 'step 5: same prices, $4,181.44')
    f.check('Unfulfilled' not in t, 'step 5: a converted quote is a Draft, not Unfulfilled')


PLAN = [('10% off, with one item on its own price', '$12.25'), ('Three customers on the list', 'Marlow Roofing and Frame'),
        ('Pinecrest has a quote out', 'Q-1087'), ('The quote is priced from the list', money(N.C2_TOTAL)),
        ('The order keeps the list prices', 'SO-30412')]
f = run_all(2, PLAN, [money(N.C2_TOTAL), 'SO-30412', 'Draft'],
            extra={'before': {0: start, 1: items, 2: customers, 3: quotes, 4: quote}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
