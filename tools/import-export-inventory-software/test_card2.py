#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/import-export-inventory-software/test_card2.py. Sums are asserted in numbers_check.py first."""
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


def ids(j, vals):
    return '|'.join(str(v) for v in vals)


def start(pg, f):
    f.check(scr(pg) == 'Plan by time', 'start: Planning, Plan by time')
    t = pgt(pg)
    f.check('CP-24E' in t and 'CS-3E' in t and 'Plan by item' in t, 'start: CP-24E and CS-3E on the grid, Plan by item tab')
    for w in N.WEEKS[1:]:
        f.check(w in t, 'start: week %s' % w)
    f.check(txt(pg, ['st-0-%d' % i for i in range(6)]) == '|'.join(map(str, N.CP_ST)), 'start: CP-24E starting inventory %s' % N.CP_ST)
    f.check(txt(pg, ['en-0-%d' % i for i in range(6)]) == '|'.join(map(str, N.CP_EN)), 'start: CP-24E ending inventory %s' % N.CP_EN)
    f.check(txt(pg, ['en-1-%d' % i for i in range(6)]) == '|'.join(map(str, N.CS_EN)), 'start: CS-3E ending inventory %s' % N.CS_EN)
    f.check(js(pg, "return r.querySelectorAll('#pg input').length") == 0, 'start: no typing field')


def planned(pg, f):
    f.check(scr(pg) == 'Plan by time', 'step 1: still the grid')
    f.check(txt(pg, ['pl-4']) == '60' and txt(pg, ['en-1-%d' % i for i in range(6)]) == '|'.join(map(str, N.CS_EN2)), 'step 1: 60 ctn planned in 1/3, CS-3E ending %s' % N.CS_EN2)


def byitem(pg, f):
    f.check(scr(pg) == 'Plan by item', 'step 2: Plan by item')
    t = pgt(pg)
    f.check(txt(pg, ['nt-%d' % i for i in range(5)]) == '|'.join(map(str, N.NET)), 'step 2: Net %s, ascending' % N.NET)
    f.check(txt(pg, ['op-0']) == '0', 'step 2: CS-3E Open PO is 0, the plan created nothing')
    f.check('Buy' in t and 'On hand' in t and 'Min stock level' in t, 'step 2: Buy button and columns')


def newpo(pg, f):
    f.check(scr(pg) == 'New purchase order', 'step 3: New purchase order')
    t = pgt(pg)
    f.check('Orvane Enamel Works' in t and 'OEW-CS3E' in t and '86.40' in t, 'step 3: vendor, vendor SKU and price filled in')
    f.check(txt(pg, ['p-q']) == '1' or '1 ctn' in txt(pg, ['p-q']) or txt(pg, ['p-q']).strip() == '1', 'step 3: quantity 1')


def qty(pg, f):
    f.check(scr(pg) == 'New purchase order', 'step 4: still New purchase order')
    f.check(txt(pg, ['p-t']) == '$5,184.00' or '5,184.00' in txt(pg, ['p-t']), 'step 4: 60 x 86.40 = $5,184.00')
    f.check('60' in txt(pg, ['p-q']), 'step 4: quantity 60 ctn')


def end(pg, f):
    f.check(scr(pg) == 'Purchase order', 'step 5: Purchase order saved')
    t = pgt(pg)
    f.check('PO5150' in t and 'Open' in t and '5,184.00' in t, 'step 5: PO5150, Open, $5,184.00')


PLAN = [('Try a planned purchase on the weekly grid', '60'), ('A plan is not an order', 'Net'), ('Buy opens the order with the vendor and price filled in', 'OEW-CS3E'),
        ('Order what the weeks call for', '5,184.00'), ('On the water as soon as it is sent', 'PO5150')]
f = run_all(2, PLAN, ['PO5150', '5,184.00'], extra={'before': {0: start, 1: planned, 2: byitem, 3: newpo, 4: qty}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
