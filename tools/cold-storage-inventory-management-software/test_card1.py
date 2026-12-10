#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/cold-storage-inventory-management-software/test_card1.py. The sums are asserted in numbers_check.py
first, and the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 60 + 40 = 100 cs expected, 60 received + 40 open, Received % 0% then 50%
from cs_tests import run_all, js


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    f.check(scr(pg) == 'Receiving', 'start: Operations, Receiving')
    t = pgt(pg)
    f.check('Awaiting Shipment' in t and 'Receiving In Progress' in t and all(p[0] in t for p in N.POS), 'start: Awaiting Shipment tab with PO-3318, PO-3321 and PO-3324')
    f.check(t.count('0%') == N.LIST_ROWS and 'RCV-0207' not in t and N.LOT not in t and 'Completed' not in t, 'start: Received % is 0% on all 12 rows, nothing from inside the order yet')
    f.check(all(h in t for h in ('PO #', 'Vendor', 'Items', 'Received %', 'PO Status', 'Fulfillment status')), 'start: the six list columns')


def order(pg, f):
    f.check(scr(pg) == 'Purchase order' and txt(pg, ['ex-t', 'pr-0', 'pr-1']) == '%d|0 of %d|0 of %d' % (N.EXPECTED, N.PO[0][2], N.PO[1][2]), 'step 1: PO-3318, 60 + 40 = 100 cs expected, 0 of 60 and 0 of 40')
    t = pgt(pg)
    f.check('Receive' in t and 'SA-14' in t and 'HB-16' in t and 'RCV-0207' not in t, 'step 1: two lines, a Receive button, no ticket yet')


def ticket(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Receiving ticket' and 'RCV-0207' in t and 'In progress' in t, 'step 2: ticket RCV-0207, In progress')
    f.check(t.count('Accept') == 2 and t.count('Reject') == 2 and txt(pg, ['pr-0', 'pr-1']) == '0 of 60|0 of 40', 'step 2: Accept and Reject on both lines, 0 of 60 and 0 of 40')


def form(pg, f):
    f.check(scr(pg) == 'Receive items' and txt(pg, ['f-q', 'f-lot', 'f-exp', 'f-bin']) == '%d cs|%s|%s|%s' % (N.RCV_QTY, N.LOT, N.EXP, N.BIN), 'step 3: 60 cs, lot MS-2611A, Feb 9, 2028, bin F1-03')
    t = pgt(pg)
    f.check('Save & Print' in t and 'Pallet' in t and 'Active' in t, 'step 3: Save & Print, package type Pallet, status Active')


def saved(pg, f):
    f.check(txt(pg, ['pr-0', 'pr-1']) == '%d of %d|0 of %d' % (N.RCV_QTY, N.PO[0][2], N.PO[1][2]), 'step 4: SA-14 60 of 60, HB-16 0 of 40')
    f.check(txt(pg, ['lb-n', 'lb-q', 'lb-lot', 'lb-bin', 'lb-exp']) == '%s|%d cs|%s|%s|%s' % (N.LABEL, N.RCV_QTY, N.LOT, N.BIN, N.EXP), 'step 4: printed label 71802, 60 cs, lot MS-2611A, bin F1-03, Feb 9, 2028')
    f.check('Receiving saved successfully' in pgt(pg), 'step 4: Receiving saved successfully')


def finish(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Receiving ticket' and 'Finish this ticket' in t and 'Close the purchase order' in t and 'The purchase order stays open' in t, 'step 5: Finish this ticket or Close the purchase order')
    f.check(txt(pg, ['rc-0', 'rc-1']) == '%d cs|0 of %d cs' % (N.RCV_QTY, N.PO[1][2]), 'step 5: received on PO-3318: SA-14 60 cs, HB-16 0 of 40 cs')


def end(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Receiving' and txt(pg, ['pct', 'open-q']) == '%d%%|%d' % (N.PCT_AFTER, N.OPEN_QTY), 'step 6: PO-3318 at 50% received, 40 cs of HB-16 still expected')
    f.check('RCV-0207' in t and 'Completed' in t and 'Receiving In Progress' in t and 'PO-3318' in t, 'step 6: RCV-0207 Completed, PO-3318 on the Receiving In Progress tab')


PLAN = [('Two lines expected today', '%d cs' % N.EXPECTED), ('Receiving happens on a ticket', 'RCV-0207'),
        ('Lot, expiration and bin on one form', N.LOT), ('A pallet label with its expiration', N.LABEL),
        ('Finish the ticket, keep the PO open', 'Close the purchase order'), ('The late line stays open', '%d%%' % N.PCT_AFTER)]
f = run_all(1, PLAN, ['%d%%' % N.PCT_AFTER, 'RCV-0207'], extra={'before': {0: start, 1: order, 2: ticket, 3: form, 4: saved, 5: finish}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
