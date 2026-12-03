#!/usr/bin/env python3
"""Card 4 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/chemicals/test_card4.py. The brief's sums are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts 3 + 2 + 1 = 6 totes, 4 on hand, 2 short, 2 at $285.00 = $570.00)
from chem_tests import run_all, js, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Planning', 'start: the planning screen')
    t = pgt(pg)
    f.check('No week open' in t, 'start: no week open before Open week')
    f.check(not any(x in t for x in ('3,000', 'MO-2071', '+700', 'PO-3318', 'short')), 'start: nothing derived from the week before Open week')
    readonly_start(pg, f, 'Dec 7 to Dec 13')


def week(pg, f):
    f.check(txt(pg, ['w-n', 'w-gal']) == '3|3,000 gal', 'step 1: three batches, 3,000 gal')
    f.check(txt(pg, ['rb-0', 'rb-1', 'rb-2', 'rb-3']) == '+700 gal|+150 gal|+225 gal|+60 gal', 'step 1: raw balances +700, +150, +225, +60')
    f.check(js(pg, "return !r.getElementById('cb-3')"), 'step 1: no container balances before Containers')


def cont(pg, f):
    f.check(txt(pg, ['cb-0', 'cb-1', 'cb-2', 'cb-3']) == '+100|+40|+6|-2', 'step 2: containers +100, +40, +6, -2 totes')


def short(pg, f):
    f.check(txt(pg, ['tn-0', 'tn-1', 'tn-2', 't-need', 't-oh', 't-sh']) == '3|2|1|6|4|2', 'step 3: 3 + 2 + 1 = 6 needed, 4 on hand, 2 short')


def po(pg, f):
    f.check(txt(pg, ['po-q', 'po-tot']) == '2 totes|$570.00' and '$285.00' in pgt(pg) and 'PO-3318' in pgt(pg), 'step 4: PO-3318, 2 at $285.00 = $570.00')


def end(pg, f):
    f.check(txt(pg, ['rc-q', 'rc-oh', 'rc-sh']) == '2 of 2|6|0', 'step 5: 2 of 2 received, 6 on hand, 0 short')


PLAN = [('Open a week of batches', '3,000 gal'), ('Containers checked too', '-2'),
        ('The shortage by batch', '2 short'), ('Raise the purchase order', '$570.00'),
        ('Receive it into stock', '2 of 2')]
f = run_all(4, PLAN, ['2 of 2', 'PO-3318'], extra={'before': {0: start, 1: week, 2: cont, 3: short, 4: po}, 'after': end},
            drag=no_typing(4, 'Dec 7 to Dec 13'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
