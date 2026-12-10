#!/usr/bin/env python3
"""Card 4 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/project-based-inventory-software/test_card4.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 100 + 0 = 100 ft on the line, Truck 2 40 + 100 = 140 ft kept for the test
from pbi_tests import run_all, js


def ids(pg, names):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % names)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    f.check(scr(pg) == 'Receiving', 'start: Receiving, the Purchase orders tab')
    t = pgt(pg)
    f.check(all(x in t for x in ('Purchase orders', 'Transfer orders', 'Receiving tickets', 'Receive without PO')), 'start: three tabs and the Receive without PO button')
    f.check(all(p[0] in t for p in N.POS) and N.NEW_PO not in t, 'start: 3 orders, the new one does not exist yet')


def blank(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'New receiving' and 'Select a vendor' in t and 'Add items using the button above, then accept or reject them here.' in t, 'step 1: a new receiving page, vendor empty, the empty items text')
    f.check(js(pg, "return r.getElementById('b-add').disabled") is True and 'Harbor Point Plumbing Supply' in t, 'step 1: Add items is off until a vendor is set, the vendor list is open')


def vendor(pg, f):
    t = pgt(pg)
    f.check(ids(pg, ['v-v', 'v-ref']) == 'Harbor Point Plumbing Supply|CT-58114', 'step 2: vendor Harbor Point Plumbing Supply, vendor reference CT-58114')
    f.check(js(pg, "return r.getElementById('b-add').disabled") is False, 'step 2: Add items is on')


def line(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Purchase order' and N.NEW_PO in t and 'Open' in t and 'PEX-12' in t, 'step 3: PO-5119-M is Open with one line, PEX-12')
    f.check(ids(pg, ['l-q']) == '0 ft', 'step 3: nothing received yet')


def accept(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Receive items' and 'Receive an item to accept it into inventory, ready to use.' in t, 'step 4: the Receive items dialog')
    f.check(ids(pg, ['rc-q', 'rc-b']) == '%d ft|TRK2 (Truck 2)' % N.RCV[1], 'step 4: %d ft into the bin TRK2 (Truck 2)' % N.RCV[1])


def received(pg, f):
    t = pgt(pg)
    f.check('Marked this item as received.' in t and ids(pg, ['l-q']).startswith('%d ft' % N.LINE_QTY), 'step 5: Marked this item as received, line quantity %d ft' % N.LINE_QTY)
    f.check(ids(pg, ['l-a', 'l-r']).replace('|', ',') == '%d,%d' % (N.RCV[1], N.RCV[2]) and N.RCV[1] + N.RCV[2] == N.LINE_QTY, 'step 5: %d accepted, %d rejected' % (N.RCV[1], N.RCV[2]))
    f.check(js(pg, "return r.getElementById('b-fin').disabled") is not True, 'step 5: Finish receiving is on')


def end(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Receiving' and N.NEW_PO in t and 'Closed' in t and 'CT-58114' in t, 'step 6: PO-5119-M Closed with vendor ref CT-58114 in the list')
    f.check(js(pg, "return r.querySelectorAll('#pg .row:not(.h)')[0].innerText").startswith(N.NEW_PO), 'step 6: the new order is first in the list')


PLAN = [('No PO, just a counter purchase', 'Select a vendor'), ('The counter ticket on the record', 'CT-58114'),
        ('One line for the PEX tube', N.NEW_PO), ('Choose the truck bin', 'TRK2'), ('On the truck', 'Marked this item as received.'),
        ('Closed out, nothing to chase', 'Closed')]
f = run_all(4, PLAN, [N.NEW_PO, 'Closed'], extra={'before': {0: start, 1: blank, 2: vendor, 3: line, 4: accept, 5: received}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
