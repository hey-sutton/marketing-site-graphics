#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/lumber-inventory-software/test_card1.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 600 + 240 = 840 pcs, bundles of 150, 150 + 150 = 300 of 600 pcs, 300 pcs open, labels 50211 and 50212
from lumber_tests import run_all, js


def pcs(n):
    return '{:,} pcs'.format(n)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def prog(a, b):
    return '%s of %s' % ('{:,}'.format(a), pcs(b))


def start(pg, f):
    f.check(scr(pg) == 'Receiving', 'start: Purchasing, the Receiving list')
    t = pgt(pg)
    f.check(all(x in t for x in ('Awaiting shipment', 'Receiving in progress', 'Received', 'RCV-2043', 'PO-6120', 'Northfork Sawmill', 'Shipped', 'Fulfillment status')), 'start: the filters and the ticket row with its PO, vendor and Shipped status')
    f.check(not any(x in t for x in ('NS-30417', '50211', 'Label', 'In progress')), 'start: nothing from inside the ticket')


def ticket(pg, f):
    f.check(scr(pg) == 'Receipt' and txt(pg, ['pr-0', 'pr-1']) == '%s|%s' % (prog(0, 600), prog(0, 240)), 'step 1: RCV-2043, 0 of 600 and 0 of 240 pcs')
    f.check(N.C1_ORDERED == 840 and 'In progress' in pgt(pg) and 'Accept' in pgt(pg), 'step 1: In progress, an Accept on each line (600 + 240 = 840 pcs)')


def dlg1(pg, f):
    b = N.C1_BUNDLES[0]
    f.check(scr(pg) == 'Receive dialog' and txt(pg, ['d-q', 'd-l', 'd-b', 'd-n']) == '%s|%s|%s|1' % (pcs(b[1]), b[0], b[2]), 'step 2: 150 pcs, lot NS-30417, Bay C2, 1 label')
    f.check('Expected: 600 pcs' in pgt(pg) and 'Save & print' in pgt(pg), 'step 2: Expected 600 pcs, Save & print')


def lab1(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['pr-0', 'pr-1']) == '%s|%s' % (prog(N.C1_AFTER1, 600), prog(0, 240)), 'step 3: 150 of 600 pcs, 0 of 240 pcs')
    f.check('Label #50211' in t and 'Received qty' in t and 'PO-6120' in t and 'RCV-2043' in t and 'Northfork Sawmill' in t, 'step 3: label 50211 with qty, PO#, ticket # and supplier')
    f.check('50212' not in t, 'step 3: only the first label')


def dlg2(pg, f):
    b = N.C1_BUNDLES[1]
    f.check(scr(pg) == 'Receive dialog' and txt(pg, ['d-q', 'd-l', 'd-b']) == '%s|%s|%s' % (pcs(b[1]), b[0], b[2]), 'step 4: 150 pcs, lot NS-30418, Bay C3')


def lab2(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['pr-0', 'pr-1']) == '%s|%s' % (prog(N.C1_AFTER2, 600), prog(0, 240)), 'step 5: 150 + 150 = 300 of 600 pcs, 0 of 240 pcs')
    f.check('Label #50212' in t and '50211' in t and N.C1_OPEN == 300, 'step 5: label 50212, both bundles listed, 300 pcs still expected')
    f.check('Partially' not in t, 'step 5: no invented status chip')


def end(pg, f):
    b = N.C1_BUNDLES[1]
    f.check(scr(pg) == 'Inventory details' and txt(pg, ['v-l', 'v-q', 'v-b']) == '%s|%s|%s' % (b[0], pcs(b[1]), b[2]), 'step 6: inventory 50212, lot NS-30418, 150 pcs, Bay C3')
    f.check('PO-6120' in pgt(pg) and '50212' in pgt(pg), 'step 6: from PO-6120')


PLAN = [('A mill truck, one receiving ticket', 'RCV-2043'), ('Receive the first bundle', 'NS-30417'),
        ('One bundle, one label', 'Label #50211'), ('The next bundle has its own tag', 'NS-30418'),
        ('Two bundles in, the rest still expected', 'Label #50212'), ('Trace any bundle by its mill tag', 'Inventory details')]
f = run_all(1, PLAN, ['NS-30418', 'Bay C3', pcs(150), '50212'],
            extra={'before': {0: start, 1: ticket, 2: dlg1, 3: lab1, 4: dlg2, 5: lab2}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
