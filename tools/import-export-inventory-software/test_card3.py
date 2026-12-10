#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/import-export-inventory-software/test_card3.py. Sums are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N
from iex_tests import run_all, js


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def d(x):
    return x.strftime('%b') + ' ' + str(x.day)


def start(pg, f):
    f.check(scr(pg) == 'Item', 'start: Inventory, item GJ-1L')
    t = pgt(pg)
    f.check('GJ-1L' in t and 'Accounts' in t and 'Vendors list' in t and 'Customers list' in t and 'Reorder timing' in t, 'start: GJ-1L, Accounts tab, Vendors list, Customers list, Reorder timing')
    f.check(txt(pg, ['lt']) == '%d days' % N.LEAD, 'start: lead time %d days' % N.LEAD)
    f.check(js(pg, "return r.querySelectorAll('#pg input').length") == 0, 'start: no typing field')


def timing_(pg, f):
    f.check(scr(pg) == 'Reorder timing', 'step 1: Reorder timing app')
    f.check(txt(pg, ['cv-0', 'cv-1', 'cv-2']) == '|'.join(map(str, N.COVER)), 'step 1: days of cover %s' % N.COVER)
    f.check(txt(pg, ['ob-0', 'ob-1']).startswith('%s' % d(N.ORDER_BY[0])) and d(N.ORDER_BY[1]) in txt(pg, ['ob-1']) and d(N.ORDER_BY[2]) in txt(pg, ['ob-2']),
            'step 1: order by %s, %s, %s' % tuple(d(x) for x in N.ORDER_BY))
    t = pgt(pg)
    f.check('%d late' % N.LATE[0] in t.replace('days late', 'late').replace(' days', '') or str(N.LATE[0]) in t, 'step 1: GJ-1L is %d days late' % N.LATE[0])
    f.check(txt(pg, ['mn-0', 'mn-1', 'mn-2']) == '|'.join(str(x[3]) for x in N.RT), 'step 1: min stock now %s' % [x[3] for x in N.RT])
    f.check(txt(pg, ['sg-0', 'sg-1', 'sg-2']) == '|'.join(map(str, N.SUGG)), 'step 1: suggested min %s' % N.SUGG)


def review(pg, f):
    f.check(scr(pg) == 'Review before update', 'step 2: Review before update')
    t = pgt(pg)
    f.check(txt(pg, ['rv-GJ-1L', 'rv-GJ-2L']).replace(' ', '').endswith('%d|%d' % (N.SUGG[0], N.SUGG[1])) or (str(N.SUGG[0]) in txt(pg, ['rv-GJ-1L']) and str(N.SUGG[1]) in txt(pg, ['rv-GJ-2L'])), 'step 2: GJ-1L %d and GJ-2L %d' % (N.SUGG[0], N.SUGG[1]))
    f.check('Update 2 items' in t and 'GC-4S' in t, 'step 2: Update 2 items, GC-4S left out')


def updated(pg, f):
    f.check(scr(pg) == 'Reorder timing', 'step 3: back on the app')
    t = pgt(pg)
    f.check('2 items updated' in t and 'Plan by item' in t, 'step 3: 2 items updated, Plan by item button')
    f.check(txt(pg, ['mn-0', 'mn-1', 'mn-2']) == '|'.join(map(str, N.SUGG)), 'step 3: min stock now %s' % N.SUGG)


def end(pg, f):
    f.check(scr(pg) == 'Plan by item', 'step 4: Plan by item')
    f.check(txt(pg, ['nt-GJ-1L', 'nt-GJ-2L', 'nt-GC-4S']).replace('Net ', '') == '|'.join(map(str, N.NET3)), 'step 4: Net %s' % N.NET3)
    f.check('Buy' in pgt(pg), 'step 4: Buy shown')


PLAN = [('Order by date from the lead time', 'Nov 4'), ('Cover the lead time plus a safety margin', '270'),
        ('Min stock level written to the items', '2 items updated'), ('Plan by item now flags both for buying', '-216')]
f = run_all(3, PLAN, ['-216', '270'], extra={'before': {0: start, 1: timing_, 2: review, 3: updated}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
