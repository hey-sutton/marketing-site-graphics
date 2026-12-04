#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/wholesale-inventory-software/test_card3.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 40 + 48 + 60 + 60 + 45 + 36 = 289 cases, 7 scanned, 6 on the shipment
from wis_tests import run_all, js, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Pick list', 'start: the pick list for SO-10487')
    t = pgt(pg)
    f.check(not any(x in t for x in ('DS-24V', 'lavender', 'PLT-30398', 'Wrong item')), 'start: nothing about the scan before Scan')
    readonly_start(pg, f, 'LB-50317')


def blocked(pg, f):
    t = pgt(pg)
    f.check('DS-24V' in t and 'lavender' in t and 'DS-24L' in t and 'not picked' in t, 'step 1: DS-24V lavender blocked, the line needs DS-24L lime')
    f.check(t.index(N.LABELS[0][0]) < t.index(N.LABELS[1][0]), 'step 1: labels oldest first, LB-50288 before LB-50342')


def picked(pg, f):
    f.check(txt(pg, ['pk-t']) == '%d cs' % N.CASES, 'step 2: all 6 lines picked, 289 cs')


def flagged(pg, f):
    f.check(txt(pg, ['ld-s', 'ld-m', 'ld-x']) == '%d|%d|1' % (N.SCANNED, len(N.PALLETS)), 'step 3: 7 scanned, 6 matched, 1 extra')
    t = pgt(pg)
    f.check('PLT-30398' in t and 'SO-10476' in t and str(N.XP_CASES) in t, 'step 3: PLT-30398 (42 cs) belongs to SO-10476')


def clean(pg, f):
    f.check(txt(pg, ['ld-s', 'ld-x', 'ld-of', 'ld-c']) == '%d|0|6 of 6|%d' % (len(N.PALLETS), N.CASES), 'step 4: 6 of 6 pallets, 0 extra, 289 cases')


def end(pg, f):
    f.check(txt(pg, ['sh-c']) == str(N.CASES) and 'Awaiting Pickup' in pgt(pg) and 'Packed' in pgt(pg), 'step 5: SHP-4412 Awaiting Pickup, 289 cases, order Packed')


PLAN = [('A lookalike is blocked at the pick', 'DS-24V'), ('The right item, oldest first', '289 cs'),
        ('An extra pallet is flagged', 'PLT-30398'), ('The truck matches the order', '6 of 6'),
        ('Checked before the slip prints', 'Awaiting Pickup')]
f = run_all(3, PLAN, ['289', 'SHP-4412'], extra={'before': {0: start, 1: blocked, 2: picked, 3: flagged, 4: clean}, 'after': end},
            drag=no_typing(3, 'LB-50317'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
