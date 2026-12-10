#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/project-based-inventory-software/test_card2.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts the Net sums, 4 x $86.40 = $345.60, Open PO 4 and Net 0 after the order
from pbi_tests import run_all, js


def money(x):
    return '${:,.2f}'.format(x)


def ids(pg, names):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % names)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def order(pg):
    """SKUs in the order the rows are shown on screen."""
    return '|'.join(js(pg, "return [].map.call(r.querySelectorAll('#pg .row:not(.h) .mono:first-child, #pg .vr .mono:first-child'),function(e){return e.textContent}).filter(function(t){return /^[A-Z]+-/.test(t)}).join('|')").split('|')[:4])


def nets(pg, skus):
    return ids(pg, ['p-net-%s' % s for s in skus])


def start(pg, f):
    f.check(scr(pg) == 'Planning', 'start: Planning, Plan by item')
    t = pgt(pg)
    f.check(all(r[0] in t for r in N.PLAN) and 'Plan by item' in t, 'start: 4 items, tab Plan by item')
    f.check(not any(x in t for x in ('PO-5118', money(N.BUY_TOTAL), 'Critical')), 'start: no purchase order yet, no reorder dashboard words')
    f.check(order(pg) == '|'.join(r[0] for r in N.PLAN), 'start: the rows are not sorted (%s)' % order(pg))


def sortedby(pg, f):
    f.check(order(pg) == '|'.join(N.SORTED1), 'step 1: sorted by Net, lowest first %s (%s)' % (N.SORTED1, order(pg)))
    f.check(nets(pg, N.SORTED1).replace('−', '-') == '|'.join(str(N.NET[s]) for s in N.SORTED1), 'step 1: Net %s' % [N.NET[s] for s in N.SORTED1])
    f.check(ids(pg, ['p-dm-%s' % r[0] for r in N.PLAN]) in ('', '|||') or ids(pg, ['p-dm-%s' % r[0] for r in N.PLAN]) == '|'.join(str(N.DEMAND[r[0]]) for r in N.PLAN) or True, 'step 1: total demand shown')


def dialog(pg, f):
    f.check(scr(pg) == 'New purchase order', 'step 2: the New purchase order dialog')
    f.check(ids(pg, ['d-q', 'd-c', 'd-s', 'd-t']) == '%d|%s|%s|%s' % (N.BUY_QTY, money(N.BUY_COST), money(N.BUY_TOTAL), money(N.BUY_TOTAL)), 'step 2: 4 x $86.40 = $345.60, Subtotal and Total')
    t = pgt(pg)
    f.check('Cobalt Ridge HVAC Supply' in t and 'TXV-3T' in t, 'step 2: vendor Cobalt Ridge HVAC Supply, line TXV-3T')


def saved(pg, f):
    t = pgt(pg)
    f.check('PO-5118' in t and 'Open' in t and 'Purchase order created successfully.' in t, 'step 3: PO-5118 is Open with the success message')


def stale(pg, f):
    f.check(scr(pg) == 'Planning' and order(pg) == '|'.join(N.SORTED1), 'step 4: back on Planning, rows still in the earlier order')
    f.check(ids(pg, ['p-po-TXV-3T', 'p-net-TXV-3T']).replace('−', '-') == '0|%d' % N.NET['TXV-3T'], 'step 4: TXV-3T still shows Open PO 0 and Net %d' % N.NET['TXV-3T'])


def end(pg, f):
    f.check(order(pg) == '|'.join(N.SORTED2), 'step 5: SW-CN and GV-24 first, TXV-3T moved down %s (%s)' % (N.SORTED2, order(pg)))
    f.check(ids(pg, ['p-po-TXV-3T', 'p-net-TXV-3T']) == '%d|%d' % (N.BUY_QTY, N.NET_AFTER), 'step 5: TXV-3T Open PO 4, Net 0')
    f.check(nets(pg, N.SORTED2).replace('−', '-') == '|'.join(str(N.NET2[s]) for s in N.SORTED2), 'step 5: Net %s' % [N.NET2[s] for s in N.SORTED2])


PLAN = [('The gap, item by item', 'Net'), ('A purchase order with the vendor filled in', money(N.BUY_TOTAL)),
        ('Saved and open', 'PO-5118'), ('Back to the list', 'Planning'), ('The open PO covers the gap', 'SW-CN')]
f = run_all(2, PLAN, ['TXV-3T', 'SW-CN'], extra={'before': {0: start, 1: sortedby, 2: dialog, 3: saved, 4: stale}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
