#!/usr/bin/env python3
"""Card 4 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/3pl-inventory-software/test_card4.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 0.50 x 0.90 = 0.45 and the other rates, 18 x 30 = 540, 243.00 + 126.00 + 223.20 + 99.00 = 691.20
from tpl_tests import run_all, js, testlib  # noqa: E402


def money(c):
    return '${:,.2f}'.format(c / 100)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    f.check(scr(pg) == 'Price lists', 'start: Sales, Price lists')
    t = pgt(pg)
    f.check(all(p[0] in t for p in N.PRICE_LISTS[:3]) and 'Item count' in t and 'Customer count' in t, 'start: the three client price lists, Item count and Customer count')
    f.check(js(pg, "return r.querySelectorAll('#pg .row:not(.h)').length") == len(N.PRICE_LISTS), 'start: one row per price list')
    f.check(not any(x in t for x in ('Service item', 'Draft', 'SO-9240', 'Create billing orders')), 'start: nothing from inside a price list or the billing screen')


def rates(pg, f):
    f.check(scr(pg) == 'Price list' and 'Discount' in pgt(pg), 'step 1: the price list, Adjust all: Discount 10%')
    f.check(txt(pg, ['d-0', 'd-1', 'd-2', 'd-3']) == '|'.join(money(r[1]) for r in N.RATES), 'step 1: default prices $0.50, $10.00, $0.40, $5.00')
    f.check(txt(pg, ['u-0', 'u-1', 'u-2', 'u-3']) == '|'.join(money(u) for u in N.UPD), 'step 1: updated prices $0.45, $9.00, $0.36, $4.50')
    f.check('$0.45 a position day' in testlib.cap_text(pg), 'step 1: the caption names the storage rate')


def month(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Month end billing' and 'Position days' in t and 'Receiving pallets' in t and 'Order lines' in t and 'Outbound pallets' in t or ph_ok(pg), 'step 2: the Month end billing table')
    f.check(txt(pg, ['pd-0', 'pd-1', 'pd-2']) == '540|360|780', 'step 2: position days 540, 360, 780')
    f.check(t.count('Ready') >= 2 and 'Needs Review' in t, 'step 2: two Ready, one Needs Review')
    f.check('Create billing orders (%d)' % N.READY in t, 'step 2: the button reads Create billing orders (2)')
    if not ph_ok(pg):
        f.check(all(x in t for x in ('14', '620', '22', '9', '410', '15', '20', '1,150', '31')), 'step 2: receiving pallets, order lines and outbound pallets for every client')


def ph_ok(pg):
    return js(pg, "return r.querySelector('.shot').classList.contains('ph')")


def created(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['sn']) == '2' and 'billing orders created as Draft' in t, 'step 3: 2 billing orders created as Draft')
    f.check('SO-9240' in t and 'SO-9241' in t and 'Needs Review' in t, 'step 3: SO-9240 and SO-9241, Bramblewick stays Needs Review')
    f.check('Create billing orders' not in t, 'step 3: the button is gone once the orders exist')


def end(pg, f):
    f.check(scr(pg) == 'Sales order' and 'SO-9240' in pgt(pg) and 'Draft' in pgt(pg), 'step 4: Sales order SO-9240, Draft')
    f.check(txt(pg, ['l-0', 'l-1', 'l-2', 'l-3']) == '|'.join(money(x) for x in N.LINES), 'step 4: $243.00, $126.00, $223.20, $99.00')
    f.check(txt(pg, ['t-tot']) == money(N.TOTAL), 'step 4: total $691.20')
    f.check(pgt(pg).count('Service item') >= 4 or ph_ok(pg), 'step 4: every line is a Service item')


PLAN = [('The client\'s rates, set once', '$0.45'), ('The month, counted for every client', '540'),
        ('One order per client, ready to check', 'SO-9241'), ('The month on one order', '$691.20')]
f = run_all(4, PLAN, ['$691.20', 'SO-9240'], extra={'before': {0: start, 1: rates, 2: month, 3: created}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
