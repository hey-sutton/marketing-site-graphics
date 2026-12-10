#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/project-based-inventory-software/test_card1.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 6 + 4 + 3 + 12 = 25 ea plus 50 ft, 5 lines scanned, added and picked
from pbi_tests import run_all, js


def ids(pg, names):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % names)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def q(t):
    return '%d %s' % (t[2], t[3])


def start(pg, f):
    f.check(scr(pg) == 'Transfer orders', 'start: Inventory, the Transfer orders list')
    t = pgt(pg)
    f.check('All' in t.split() and 'Draft' not in t and 'Received' not in t, 'start: the only tab is All, no Draft tab, no Received status')
    f.check(all(e[0] in t for e in N.EARLIER) and 'TO-0412' not in t, 'start: 3 earlier orders, the new order does not exist yet')
    f.check('New transfer order' in t and not any(x[0] in t for x in N.TO), 'start: the New transfer order button, no items yet')


def typed(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Transfer order type' and all(x in t for x in ('Manual', 'Auto-pick', 'Auto-receive')), 'step 1: three transfer order types')
    f.check(js(pg, "return r.querySelector('.rc.on b').textContent") == 'Auto-receive', 'step 1: Auto-receive is selected (the type used last)')


def blank(pg, f):
    t = pgt(pg)
    f.check('Main shop' in t and 'Select an address' in t and 'No items yet' in t, 'step 2: From Main shop, To empty, No items yet')
    f.check(js(pg, "return r.getElementById('b-pick').disabled") is True, 'step 2: Pick to populate order is off until To is set')
    f.check(all(('Truck %d' % n) in t for n in (2, 4, 6)), 'step 2: the To options are Truck 2, 4 and 6')


def toset(pg, f):
    t = pgt(pg)
    f.check('Truck 4' in t and js(pg, "return r.getElementById('b-pick').disabled") is False, 'step 3: To is Truck 4, Pick to populate order is on')
    f.check(js(pg, "return r.getElementById('b-save').disabled") is True, 'step 3: Save is off until there are items')


def scanned(pg, f):
    f.check(ids(pg, ['sc-n']) == '5 items scanned', 'step 4: 5 items scanned')
    f.check(ids(pg, ['sc-q%d' % i for i in range(5)]) == '|'.join(q(t) for t in N.TO), 'step 4: qty to pick %s' % [q(t) for t in N.TO])
    t = pgt(pg)
    f.check(all(x[0] in t and x[1] in t for x in N.TO) and 'TRK4' in t, 'step 4: items, source bins and the destination bin TRK4')
    f.check(all(('%d' % x[4]) in t for x in N.TO), 'step 4: quantity available %s' % [x[4] for x in N.TO])


def lines(pg, f):
    f.check(ids(pg, ['f-q%d' % i for i in range(5)]) == '|'.join(q(t) for t in N.TO), 'step 5: To transfer %s' % [q(t) for t in N.TO])
    f.check(ids(pg, ['f-p%d' % i for i in range(5)]).replace(' ea', '').replace(' ft', '') == '|'.join(str(t[2]) for t in N.TO), 'step 5: Picked equals To transfer')
    f.check(js(pg, "return r.getElementById('b-save').disabled") is False, 'step 5: Save is on')
    f.check(sum(t[2] for t in N.TO if t[3] == 'ea') == N.EA and sum(t[2] for t in N.TO if t[3] == 'ft') == N.FT, 'step 5: %d ea, %d ft' % (N.EA, N.FT))


def end(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Transfer order' and 'TO-0412' in t and 'Completed' in t and 'Successfully created transfer order.' in t, 'step 6: TO-0412 Completed with the success message')
    f.check(ids(pg, ['ro-q%d' % i for i in range(5)]) == '|'.join(q(x) for x in N.TO), 'step 6: five lines %s' % [q(x) for x in N.TO])
    f.check('Main shop' in t and 'Truck 4' in t and 'Auto-receive' in t, 'step 6: Main shop to Truck 4, Auto-receive')


PLAN = [('A restock starts as a transfer order', 'Auto-receive'), ('A blank order from Main shop', 'No items yet'),
        ('Each truck is a location', 'Truck 4'), ('Scan from the shop bins', '5 items scanned'),
        ('Five lines on one order', 'To transfer'), ('Done. The parts are on the truck.', 'Completed')]
f = run_all(1, PLAN, ['TO-0412', 'Completed'], extra={'before': {0: start, 1: typed, 2: blank, 3: toset, 4: scanned, 5: lines}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
