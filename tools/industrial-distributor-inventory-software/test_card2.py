#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/industrial-distributor-inventory-software/test_card2.py. The sums are asserted in numbers_check.py first,
and the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 2 x 8 = 16 each, 57.60 + 66.40 + 16.80 = $140.80 = 8 x 17.60, 11 + 5 = 16 ft, 164 ft left
from ids_tests import run_all, js


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    f.check(scr(pg) == 'Line items', 'start: Sales, Line items')
    t = pgt(pg)
    f.check('HA-06-24' in t and 'Unavailable' in t and 'Make' in t and 'Buy' in t and 'SO-30377' in t, 'start: HA-06-24 Unavailable with Make and Buy')
    f.check(not any(x in t for x in ('MO-2241', money(N.ASSY_QTY * N.UNIT_COST), 'Not Started', 'Completed')), 'start: no manufacturing order yet')


def form(pg, f):
    f.check(scr(pg) == 'New manufacturing order' and txt(pg, ['n-t', 'av-0', 'av-1', 'av-2']) == '%d|%d of %d ft|%d of %d ea|%d of %d ea' % (
        N.ASSY_QTY, N.BOM[0][5], N.NEED[0], N.BOM[1][5], N.NEED[1], N.BOM[2][5], N.NEED[2]), 'step 1: 8 ea, hose 180 of 16 ft, fittings 96 of 16 ea, crimp sleeves 52 of 16 ea')
    t = pgt(pg)
    f.check('SO-30377' in t and 'Dec 18' in t and 'Materials that will need to be selected' in t and 'Work orders that will be created' in t and 'Cut and crimp' in t, 'step 1: order, ship by, materials and the work order to be created')


def mo(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Manufacturing order' and 'MO-2241' in t and 'Not Started' in t and 'Successfully created manufacturing order for HA-06-24' in t, 'step 2: MO-2241 Not Started with the success message')
    f.check('Start job' in t and 'Cut and crimp' in t, 'step 2: the Cut and crimp work order with Start job')


def started(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Work order' and 'In Progress' in t and 'Make batch' in t and txt(pg, ['mk-q']) == str(N.ASSY_QTY) and 'S-04' in t, 'step 3: work order In Progress, Make batch prefilled with 8 and bin S-04')


def batch(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['mk-q', 'mk-m', 'pk-0', 'pk-1', 'pk-2', 'pk-3', 'pk-h']) == '%d ea|%d ea|%d ft|%d ft|%d ea|%d ea|%d ft' % (N.ASSY_QTY, N.ASSY_QTY, N.PICK_HOSE[0][1], N.PICK_HOSE[1][1], N.NEED[1], N.NEED[2], sum(p[1] for p in N.PICK_HOSE)),
            'step 4: batch of 8, hose 11 + 5 = 16 ft, fittings 16, crimp sleeves 16')
    f.check('10441' in t and '10518' in t and 'S-04' in t and 'Oldest label first' in t, 'step 4: labels 10441 and 10518, bin S-04')


def end(pg, f):
    f.check(txt(pg, ['co-m', 'co-u', 'mc-0', 'mc-1', 'mc-2', 'mc-t']) == '%s|%s|%s|%s|%s|%s' % (money(sum(N.MATL)), money(N.UNIT_COST), money(N.MATL[0]), money(N.MATL[1]), money(N.MATL[2]), money(sum(N.MATL))),
            'step 5: material $140.80, $17.60 each (57.60 + 66.40 + 16.80)')
    f.check(txt(pg, ['oh-0', 'oh-1', 'oh-2']) == '%d ft|%d ea|%d ea' % tuple(N.ON_AFTER), 'step 5: hose 164 ft, fittings 80, crimp sleeves 36 on hand')
    t = pgt(pg)
    f.check('Completed' in t and 'Fully available' in t and 'MO-2241' in t, 'step 5: MO-2241 Completed, the order line Fully available with MO-2241')


PLAN = [('The order line opens the MO', 'Materials that will need to be selected'), ('One order, one work order', 'MO-2241'),
        ('The job starts', 'In Progress'), ('Parts come off the oldest label first', '10518'),
        ('Built, costed, ready to ship', money(sum(N.MATL)))]
f = run_all(2, PLAN, [money(sum(N.MATL)), money(N.UNIT_COST), 'MO-2241'], extra={'before': {0: start, 1: form, 2: mo, 3: started, 4: batch}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
