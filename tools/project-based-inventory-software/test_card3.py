#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/project-based-inventory-software/test_card3.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 5 - 7, 10 - 16 and 2 - 3 = -9 ea, 3 items, the list row
from pbi_tests import run_all, js


def ids(pg, names):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % names)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    f.check(scr(pg) == 'Location', 'start: the New adjustment wizard on Location')
    t = pgt(pg)
    f.check(all(('%s' % k) in t for k in N.BINS) and '5 bins' in t and '1 bin' in t, 'start: locations Main shop (5 bins), Truck 2, Truck 4, Truck 6 (1 bin each)')
    f.check('Only inventories at the selected location can be adjusted.' in t and js(pg, "return r.getElementById('b-n1').disabled") is True, 'start: nothing selected, Next is off')
    f.check(not any(x in t for x in ('ADJ-0074', 'Variances', 'Review', 'Count sheet')), 'start: no count sheet, no variance tab, no new adjustment yet')


def truck(pg, f):
    f.check(js(pg, "return r.querySelector('.lcd.on b').textContent") == 'Truck 6' and js(pg, "return r.getElementById('b-n1').disabled") is False, 'step 1: Truck 6 selected, Next is on')


def inv(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Select inventory' and 'Select inventory at Truck 6' in t, 'step 2: Select inventory at Truck 6')
    f.check(all(x[0] in t for x in N.TRUCK6) and t.count('TRK6') >= len(N.TRUCK6), 'step 2: %d rows, bin TRK6' % len(N.TRUCK6))
    f.check(all(('%d' % x[2]) in t for x in N.TRUCK6) and 'ft' in t, 'step 2: qty in stock %s' % [x[2] for x in N.TRUCK6])
    n = ids(pg, ['sel-n'])
    f.check(n in ('0 items selected', 'null') or n == '', 'step 2: 0 items selected (%s)' % n)


def picked(pg, f):
    t = pgt(pg)
    f.check(ids(pg, ['sel-n']) == '%d items selected' % len(N.OFF), 'step 3: %d items selected' % len(N.OFF))
    f.check(js(pg, "return r.querySelectorAll('#pg .ck.on').length") == len(N.OFF), 'step 3: three checkboxes are ticked')
    f.check(js(pg, "return r.getElementById('b-n2').disabled") is False, 'step 3: Next is on')


def quantities(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Set quantities' and 'This adjustment will be logged with your name and today' in t, 'step 4: Set quantities and submit, logged with your name')
    f.check(ids(pg, ['q-b%d' % i for i in range(3)]) == '|'.join(str(x[2]) for x in N.OFF), 'step 4: qty before %s' % [x[2] for x in N.OFF])
    f.check(ids(pg, ['q-s%d' % i for i in range(3)]) == '|'.join(str(x[4]) for x in N.OFF), 'step 4: set to %s' % [x[4] for x in N.OFF])
    f.check(ids(pg, ['q-n%d' % i for i in range(3)]) == '|'.join(str(x[4]) for x in N.OFF), 'step 4: new qty %s' % [x[4] for x in N.OFF])
    f.check('Select a reason' in t and 'Weekly truck count' in t and js(pg, "return r.getElementById('b-cr').disabled") is True, 'step 4: reason empty, Create adjustment is off')
    f.check(all(x in t for x in ('Correction', 'Cycle count', 'Used on job')), 'step 4: reason options Correction, Cycle count, Used on job')


def reason(pg, f):
    f.check(ids(pg, ['f-r']) == 'Used on job' and js(pg, "return r.getElementById('b-cr').disabled") is False, 'step 5: reason Used on job, Create adjustment is on')


def end(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Adjustments' and 'Successfully created inventory adjustment.' in t, 'step 6: the Adjustments list with the success message')
    a = N.ADJ_LIST[0]
    f.check(all(x in t for x in (a[0], a[2], a[3], a[5])) and ids(pg, ['a-i0']) == str(N.ADJ_ITEMS), 'step 6: ADJ-0074, D. Reyes, Truck 6, 3 items, Used on job')
    f.check('Completed' in t and all(x[0] in t for x in N.ADJ_LIST), 'step 6: three adjustments, all Completed')


PLAN = [('A truck is a location', 'Truck 6'), ('What the truck holds', 'Select inventory at Truck 6'),
        ('Only what is off', '3 items selected'), ('Enter what you counted', 'Select a reason'),
        ('One reason for the adjustment', 'Used on job'), ('In the log, with your name on it', 'ADJ-0074')]
f = run_all(3, PLAN, ['ADJ-0074', 'Used on job'], extra={'before': {0: start, 1: truck, 2: inv, 3: picked, 4: quantities, 5: reason}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
