#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/wholesale-inventory-software/test_card1.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 40 + 30 + 25 + 6 = 101, $3,183.75, 6 at $48.50 = $291.00, 83 + 12 + 6 = 101, 55 cases
from wis_tests import run_all, js


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Orders', 'start: the orders list, Unfulfilled tab')
    t = pgt(pg)
    f.check('Unfulfilled' in t and 'All' not in t.split(), 'start: opens on the Unfulfilled tab, no All tab')
    f.check(not any(x in t for x in (money(sum(N.AMTS)), 'PO-2291', 'Drop Ship', 'Back Order 12')), 'start: nothing from inside the order before it is opened')


def opened(pg, f):
    f.check(txt(pg, ['t-u', 't-tot', 'q-1', 'q-3']) == '%d|%s|30 cs|6 ea' % (N.UNITS, money(sum(N.AMTS))), 'step 1: 101 units, $3,183.75, TB-33 30 cs, MB-26 6 ea')
    t = pgt(pg)
    f.check('Short' in t and 'No Stock' in t and 'In Stock' in t, 'step 1: the stock chips In Stock, Short and No Stock')


def dropship(pg, f):
    f.check(txt(pg, ['po-q', 'po-t']) == '%d ea|%s' % (N.DROP, money(N.DROP * N.DROP_COST)), 'step 2: drop ship PO, 6 ea at $48.50 = $291.00')
    t = pgt(pg)
    f.check('Harbor Point Facilities' in t and '1180 Dockside Rd' in t, 'step 2: ships to the customer address')


def covered(pg, f):
    t = pgt(pg)
    f.check('PO-2291' in t and 'Drop Ship' in t and js(pg, "return !!r.getElementById('b-bo')&&!r.getElementById('q-bo')"), 'step 3: MB-26 is a drop ship on PO-2291, TB-33 not split yet')


def split(pg, f):
    f.check(txt(pg, ['t-now', 't-bo', 't-ds', 't-u']) == '%d|%d|%d|%d' % (sum(N.SHIP_NOW), N.BACK, N.DROP, N.UNITS), 'step 4: 83 ship now + 12 back order + 6 drop ship = 101')
    f.check(txt(pg, ['q-1', 'q-bo']) == '18 cs|12 cs', 'step 4: TB-33 splits into 18 cs now and 12 cs back ordered')


def end(pg, f):
    f.check(txt(pg, ['bo-n', 'bo-c', 'bo-t']) == '%d|%d|%d cs' % (len(N.BOL), sum(b[1] for b in N.BOL), sum(b[1] for b in N.BOL)), 'step 5: 4 lines, 20 + 8 + 15 + 12 = 55 cases')
    t = pgt(pg)
    f.check(t.index('SO-10391') < t.index('SO-10422') < t.index('SO-10455') < t.index('SO-10482'), 'step 5: oldest first')
    f.check(all(k in t for k in N.BO_SKUS) and 'GL-NM' not in t and 'FC-2' not in t, 'step 5: back ordered SKUs %s, none shown in another card' % ', '.join(N.BO_SKUS))


PLAN = [('One order, two problems', money(sum(N.AMTS))), ('A drop ship PO to the vendor', money(N.DROP * N.DROP_COST)),
        ('The line is covered', 'PO-2291'), ('Ship what is in stock, back order the rest', '12 cs'),
        ('Aged back orders, oldest first', '55 cs')]
f = run_all(1, PLAN, ['55 cs', 'SO-10391'], extra={'before': {0: start, 1: opened, 2: dropship, 3: covered, 4: split}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
