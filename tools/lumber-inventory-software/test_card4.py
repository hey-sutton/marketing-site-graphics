#!/usr/bin/env python3
"""Card 4 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/lumber-inventory-software/test_card4.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 9 x 4 = 36 studs, 24 + 12 FIFO, $95.30 a panel, $381.20 for 4
from lumber_tests import run_all, js


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    f.check(scr(pg) == 'Order items', 'start: Sales, Order items')
    t = pgt(pg)
    f.check(all(x in t for x in ('SO-30451', 'WP-8X10', 'Unavailable', 'Make', 'Buy', 'Item availability', 'Associated MOs', 'Jan 12')), 'start: SO-30451, WP-8X10, Unavailable, Make and Buy')
    f.check('MO 4172' not in t and '51240' not in t, 'start: no MO yet')


def new_mo(pg, f):
    ids = ['m-n-' + b[0] for b in N.C4_BOM]
    f.check(scr(pg) == 'New manufacturing order' and txt(pg, ['m-q'] + ids) == '4 ea|' + '|'.join('%d %s' % (n, b[3]) for b, n in zip(N.C4_BOM, N.C4_NEED)), 'step 1: 4 ea, 36 pcs, 12 pcs, 12 pcs, 8 lb')
    t = pgt(pg)
    f.check('Materials that will need to be selected' in t and 'Work orders that will be created' in t and 'Assemble' in t and 'SO-30451' in t, 'step 1: the BOM materials and the Assemble work order')


def mo_page(pg, f):
    ids = ['n-' + b[0] for b in N.C4_BOM]
    f.check(scr(pg) == 'Manufacturing order' and txt(pg, ids) == '|'.join('%d %s' % (n, b[3]) for b, n in zip(N.C4_BOM, N.C4_NEED)), 'step 2: MO 4172, the four materials')
    t = pgt(pg)
    f.check('Not Started' in t and 'Not picked' in t and all(('%d %s' % (N.C4_AVAIL[b[0]], b[3])) in t for b in N.C4_BOM), 'step 2: Not Started, Not picked, availability 84, 40, 30, 25')


def wo(pg, f):
    f.check(scr(pg) == 'Work order' and txt(pg, ['o-q']) == '4 ea', 'step 3: Assemble, output 4 ea')
    t = pgt(pg)
    f.check('Backflush inventory enabled' in t and 'Staging' in t and 'Add & print label' in t, 'step 3: backflush enabled, Staging, Add & print label')


def label(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['lb-q']) == '4 ea' and 'Label #51240' in t and 'SO-30451' in t and 'Completed batches' in t and 'Complete work order' in t, 'step 4: label 51240 with MO and sales order, Completed batches')


def done(pg, f):
    t = pgt(pg)
    f.check('Completed' in t and 'MO 4172 is Completed' in t and '51240' in t, 'step 5: Assemble and MO 4172 are Completed')


def end(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Manufacturing order' and txt(pg, ['p-48110', 'p-48265', 'p-48140', 'p-48190', 'p-48205']) == '24 pcs|12 pcs|12 pcs|12 pcs|8 lb', 'step 6: studs 24 + 12 from 48110 and 48265, 12, 12, 8 lb')
    f.check(txt(pg, ['c-tot']) == money(N.C4_MATERIAL) and 'Cost summary' in t and 'Picked' in t, 'step 6: material cost $381.20')
    f.check(all(money(c) in t for c in N.C4_COSTS if c != N.C4_COSTS[0]) and money(N.C4_PER_PANEL) in t, 'step 6: line costs and $95.30 a panel')


PLAN = [('One order line becomes a manufacturing order', 'Materials that will need to be selected'), ('The BOM sets the materials', 'Not picked'),
        ('Log what the crew built', 'Backflush inventory enabled'), ('The panels get their own label', 'Label #51240'),
        ('Finish the work order', 'MO 4172 is Completed'), ('Materials were picked oldest label first', money(N.C4_MATERIAL))]
f = run_all(4, PLAN, [money(N.C4_MATERIAL), '48110', '48265'],
            extra={'before': {0: start, 1: new_mo, 2: mo_page, 3: wo, 4: label, 5: done}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
