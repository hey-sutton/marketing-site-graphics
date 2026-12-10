#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/3pl-inventory-software/test_card3.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 150 available, pick 96, 96 ordered = picked = packed = shipped on 1 pallet
from tpl_tests import run_all, js, testlib  # noqa: E402


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    f.check(scr(pg) == 'Pick', 'start: the Shipping order dialog on the Pick tab')
    t = pgt(pg)
    f.check('Shipping order #9150' in t or 'SO-9150' in t, 'start: order SO-9150')
    f.check(txt(pg, ['so-q', 'lp', 'av', 'pq']) == '%d ea|%d|%d|%d' % (N.SO_QTY, N.SO_QTY, N.AVAIL, N.PICK), 'start: Qty on SO 96 ea, left to pick 96, available 150, pick quantity 96')
    f.check('0% picked' in t or js(pg, "return r.querySelector('.shot').classList.contains('ph')"), 'start: 0% picked')
    f.check(not any(x in t for x in ('All 96 items', 'Pallet 1', 'PF-884201', 'Pinecrest')), 'start: nothing picked, packed or shipped yet')


def picked(pg, f):
    f.check(scr(pg) == 'Pick done' and txt(pg, ['pk-n', 'lp']) == '%d|0' % N.PICKED, 'step 1: all 96 items picked, left to pick 0')
    f.check('have been picked for this order' in pgt(pg) and 'Pack this order' in pgt(pg), 'step 1: completed view with Pack this order')


def pack(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Pack' and all(x in t for x in ('Box', 'Pallet', 'As is')) and 'Containers let you group inventory before shipping' in t, 'step 2: Box, Pallet and As is')


def pallet(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Pallet 1' and 'This pallet is empty' in t and txt(pg, ['pq']) == str(N.PICKED) + (' ea' if 'ea picked' not in t else ''), 'step 3: Pallet 1 is empty, 96 ea waiting')


def packed(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['pq']) in ('%d ea' % N.PACKED, str(N.PACKED)) and 'All items have been packed for this order' in t and '72018' in t, 'step 4: 96 ea of label 72018 packed, every item packed')


def ship(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Ship' and 'Awaiting shipment' in t and txt(pg, ['pq']) == str(N.PACKED) and 'Ship all packages' in t, 'step 5: Awaiting shipment, Pallet 1, 96 packed')


def end(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Shipment 1' and txt(pg, ['trk']) in ('PF-884201', '') and 'Pinecrest Freight' in t and 'Carrier' in t, 'step 6: Shipment 1, Carrier, Pinecrest Freight')
    f.check('PF-884201' in t and 'packing slip' in t.lower() and 'bill of lading' in t.lower() and 'Ship 1 package' in t, 'step 6: tracking PF-884201, packing slip and bill of lading, Ship 1 package')
    f.check('Ship %d package' % N.PALLETS in t, 'step 6: one pallet, one package')


PLAN = [('Picked from the client\'s bin', 'All 96 items'), ('Choose how it travels', 'As is'), ('A pallet for this order', 'This pallet is empty'),
        ('Packed on the pallet', 'All items have been packed'), ('Ready to ship', 'Awaiting shipment'), ('Carrier, tracking, packing slip', 'PF-884201')]
f = run_all(3, PLAN, ['PF-884201', 'Pinecrest Freight'], extra={'before': {0: start, 1: picked, 2: pack, 3: pallet, 4: packed, 5: ship}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
