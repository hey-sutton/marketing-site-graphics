#!/usr/bin/env python3
"""Card 3 (page slot 3) click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/3pl-inventory-software/test_card3.py. The sums are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # noqa: E402  (asserts 18 + 12 = 30, 30 + 24 + 12 = 66, boxes 30 and 36)
from tpl_tests import run_all, js  # noqa: E402

U = str(sum(q for *_, q in N.PICK3))
B = [str(sum(q for _, q in b)) for b in N.BOXES3]


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Shipments', 'start: the shipments list')
    t = pgt(pg)
    f.check('SO-20418' in t and 'To Fulfill' in t, 'start: the To Fulfill tab with SO-20418')
    f.check(not any(x in t for x in ('L-50612', 'SHP-8832', 'Fulfilled', 'Box 2')), 'start: no picks, boxes or shipment before Fulfill')
    f.check(js(pg, "return r.querySelectorAll('#pg input').length") == 0, 'start: no input fields')


def picks(pg, f):
    t = pgt(pg)
    f.check(all(x in t for x in ('L-50612', 'L-51044', 'L-49873', 'L-50730', 'Feb 2027', 'Apr 2027')), 'step 1: 4 labels prefilled, oldest lot first')
    f.check(t.index('L-50612') < t.index('L-51044'), 'step 1: the Feb 2027 label comes before the Apr 2027 label')


def picked(pg, f):
    f.check(txt(pg, ['pk-u', 'lf-1', 'lf-2', 'bx-1']) == '%s|0|28|%s' % (U, U), 'step 2: %s picked, L-50612 0 left, L-51044 28 left, one box' % U)


def boxed(pg, f):
    f.check(txt(pg, ['bx-1', 'bx-2']) == '|'.join(B), 'step 3: Box 1 %s, Box 2 %s' % tuple(B))


def shipped(pg, f):
    f.check(txt(pg, ['sh-u']) == U and 'Awaiting Pickup' in pgt(pg), 'step 4: SHP-8832 Awaiting Pickup, %s units' % U)


def end(pg, f):
    f.check(txt(pg, ['ps-u', 'tf-n']) == '%s|4' % U, 'step 5: packing slip %s units, 4 left to fulfill' % U)
    f.check('Fulfilled' in js(pg, "return r.querySelector('.fwin').innerText"), 'step 5: SO-20418 Fulfilled')


PLAN = [('Picks fill in oldest first', 'L-51044'), ('Every line picked', U), ('Packed into two boxes', B[1]),
        ('The shipment is created', 'SHP-8832'), ('Slip printed, order fulfilled', 'Fulfilled')]
f = run_all(3, PLAN, [U, 'SHP-8832'], extra={'before': {0: start, 1: picks, 2: picked, 3: boxed, 4: shipped}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
