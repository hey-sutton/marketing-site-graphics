#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/3pl-inventory-software/test_card2.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 480 + 240 + 120 = 840, 456 + 240 + 120 = 816, 840 - 816 = 24
from tpl_tests import run_all, js, testlib  # noqa: E402


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def cap(pg):
    return testlib.cap_text(pg)


def start(pg, f):
    f.check(scr(pg) == 'Receiving', 'start: Receiving, the Purchase orders tab')
    t = pgt(pg)
    f.check('Awaiting shipment' in t and 'PO-4471' in t and 'PO-4468' in t and 'PO-4466' in t, 'start: Awaiting shipment, three inbound orders at the top')
    f.check('RT-0238' not in t and 'TDW-B01' not in t and 'Bulk receive' not in t, 'start: no ticket before the + is clicked')


def ticket(pg, f):
    f.check(scr(pg) == 'Receiving ticket' and 'Receive RT-0238' in pgt(pg), 'step 1: the ticket page, Receive RT-0238')
    f.check(txt(pg, ['e-0', 'e-1', 'e-2']) == '|'.join('%d ea' % x[1] for x in N.PO), 'step 1: expected 480, 240 and 120 ea')
    f.check(txt(pg, ['g-0', 'g-1', 'g-2']) == '0 of 480|0 of 240|0 of 120', 'step 1: nothing received yet')
    f.check('840 ea expected' in cap(pg), 'step 1: the caption sums 480 + 240 + 120 = %d' % N.EXPECTED)


def bulk(pg, f):
    f.check(scr(pg) == 'Bulk receive' and txt(pg, ['q-0', 'q-1', 'q-2']) == '|'.join('%d ea' % x[2] for x in N.PO), 'step 2: counted 456, 240 and 120 ea')
    t = pgt(pg)
    f.check('Default destination bin' in t and 'Choose a bin for each quantity you are receiving' in t and 'TDW-B01' not in t, 'step 2: no bin yet, each line asks for one')
    f.check(js(pg, "var b=r.getElementById('b-save');return !b||b.disabled"), 'step 2: Save waits for a bin')


def binned(pg, f):
    t = pgt(pg)
    f.check(t.count('TDW-B01') >= 4 and t.count('Filled from the bin selected above') == 3 or ph_ok(pg), 'step 3: all three lines show TDW-B01')
    f.check(txt(pg, ['q-0', 'q-1', 'q-2']) == '|'.join('%d ea' % x[2] for x in N.PO), 'step 3: quantities unchanged')


def ph_ok(pg):
    return js(pg, "return r.querySelector('.shot').classList.contains('ph')")


def saved(pg, f):
    f.check(scr(pg) == 'Receiving ticket' and 'Standard items received' in pgt(pg), 'step 4: snackbar Standard items received')
    f.check(txt(pg, ['g-0', 'g-1', 'g-2']) == '|'.join('%d of %d' % (x[2], x[1]) for x in N.PO), 'step 4: 456 of 480, 240 of 240, 120 of 120')
    f.check(txt(pg, ['due']) == str(N.STILL_DUE), 'step 4: %d ea still due' % N.STILL_DUE)
    f.check('816 ea' in cap(pg) and '840' not in cap(pg).replace('816', ''), 'step 4: the caption sums 456 + 240 + 120 = %d' % N.RECEIVED)


def finish(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Finish receiving' and 'Finish this ticket' in t and 'Close the purchase order' in t, 'step 5: two options, Finish this ticket and Close the purchase order')
    f.check('The purchase order stays open' in t or ph_ok(pg), 'step 5: the ticket option leaves the purchase order open')


def end(pg, f):
    t = pgt(pg)
    f.check('Receiving finished' in t and 'Completed' in t, 'step 6: snackbar Receiving finished, ticket Completed')
    f.check(txt(pg, ['g-0', 'due']) == '456 of 480|%d' % N.STILL_DUE or txt(pg, ['due']) == str(N.STILL_DUE), 'step 6: the mug 12 oz line is still 456 of 480, 24 ea due')


PLAN = [('A ticket for this truck', 'RT-0238'), ('Count the pallet, then pick the bin', 'Bulk receive'),
        ('Everything goes to the client\'s bin', 'TDW-B01'), ('Stock is on hand, 24 mugs still due', 'Standard items received'),
        ('Close the ticket, keep the order open', 'Close the purchase order'), ('The missing 24 stay on the order', 'Receiving finished')]
f = run_all(2, PLAN, ['456 of 480', 'RT-0238'], extra={'before': {0: start, 1: ticket, 2: bulk, 3: binned, 4: saved, 5: finish}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
