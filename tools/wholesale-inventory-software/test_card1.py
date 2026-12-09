#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/wholesale-inventory-software/test_card1.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 6 + 40 + 25 = 71 units, $2,031.75, 65 cs shipped in 2 packages, 6 ea left, PO 6 x $48.50 = $291.00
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
    f.check(scr(pg) == 'Shipping orders', 'start: Shipping, the Sales orders list')
    t = pgt(pg)
    f.check('Not Shipped' in t and 'Partially fulfilled' not in t and 'Partially Fulfilled' in t, 'start: tabs, every order still Unfulfilled')
    f.check(not any(x in t for x in (money(sum(N.AMTS)), 'PO-2296', 'Draft', 'Drop Ship', 'Back Order', 'In Stock', 'No Stock')), 'start: nothing from inside the order, no back order words')
    f.check(js(pg, "return r.querySelectorAll('#pg .row:not(.h)').length") == 13, 'start: 12 orders and the paging row')


def picked(pg, f):
    f.check(scr(pg) == 'Pick', 'step 1: the Pick tab')
    f.check(txt(pg, ['q-0', 'q-1', 'q-2']) == '6 ea|40 cs|25 cs', 'step 1: ordered 6 ea, 40 cs, 25 cs')
    f.check(txt(pg, ['lp-0', 'lp-1', 'lp-2']) == '%d ea|%d cs|%d cs' % (N.LEFT[0], N.LEFT[1], N.LEFT[2]), 'step 1: left to pick 6 ea, 0, 0')
    t = pgt(pg)
    f.check('No inventory' in t and 'LB-50342' in t and 'LB-50377' in t, 'step 1: MB-26 has no inventory, the two other lines are picked')


def shipment(pg, f):
    f.check(scr(pg) == 'Shipment' and txt(pg, ['sh-c']) == '%d cs' % sum(N.SHIP), 'step 2: shipment 1, %d cs' % sum(N.SHIP))
    t = pgt(pg)
    f.check('Ship %d packages' % N.PKGS in t and t.count('As is') == N.PKGS, 'step 2: %d as is packages' % N.PKGS)


def partial(pg, f):
    f.check(scr(pg) == 'Shipping orders' and txt(pg, ['sp-c', 'sp-l']) == '%d|%d' % (sum(N.SHIP), sum(N.LEFT)), 'step 3: %d cs shipped, %d ea left' % (sum(N.SHIP), sum(N.LEFT)))
    t = pgt(pg)
    f.check('Partially fulfilled' in t and 'SO-10482' in t, 'step 3: SO-10482 is Partially fulfilled')


def order(pg, f):
    f.check(scr(pg) == 'Sales order', 'step 4: the sales order')
    f.check(txt(pg, ['t-u', 't-tot', 'q-0', 'q-1', 'q-2']) == '%d|%s|6 ea|40 cs|25 cs' % (N.UNITS, money(sum(N.AMTS))), 'step 4: 71 units, $2,031.75, three lines')
    f.check('Convert to purchase order' in pgt(pg), 'step 4: the order menu has Convert to purchase order')


def end(pg, f):
    f.check(txt(pg, ['po-q', 'po-s', 'po-t']) == '%d ea|%s|%s' % (N.PO_QTY, money(N.PO_TOTAL), money(N.PO_TOTAL)), 'step 5: PO-2296, 6 ea at $48.50 = $291.00')
    t = pgt(pg)
    f.check('Draft' in t and 'MB-26' in t and 'DS-24L' not in t and 'PT-6R' not in t, 'step 5: a Draft with only the line this vendor supplies')


PLAN = [('One order, part of it on hand', 'No inventory'), ('Ship what is on hand', 'Ship 2 packages'),
        ('The rest stays open', 'Partially fulfilled'), ('Back on the same order', money(sum(N.AMTS))),
        ('Buy the rest from the vendor', money(N.PO_TOTAL))]
f = run_all(1, PLAN, [money(N.PO_TOTAL), 'PO-2296'], extra={'before': {0: start, 1: picked, 2: shipment, 3: partial, 4: order}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
