#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/project-based-inventory-software/test_card2.py. The sums are asserted in numbers_check.py first, and
the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts short 2 + 2 + 1 = 5, 172.80 + 49.50 + 58.90 = 281.20, on hand 3, 2, 2 after receipt
from pbi_tests import run_all, js, readonly_start, no_typing


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Reorder', 'start: the reorder screen')
    t = pgt(pg)
    f.check(not any(x[0] in t for x in N.CRIT) and 'PO-3071' not in t, 'start: no critical items before Filter')
    readonly_start(pg, f, 'Critical Items')


def filtered(pg, f):
    f.check(txt(pg, ['t-sh', 'sg-0', 'sg-1', 'sg-2']) == '3|' + '|'.join(str(x) for x in N.SHORT), 'step 1: 3 short items, suggested 2, 2, 1')
    t = pgt(pg)
    f.check('SO-20417' in t and 'PO-3071' not in t, 'step 1: the job is the open sales order SO-20417')


def selected(pg, f):
    f.check(txt(pg, ['t-sel', 't-u', 't-v']) == '3|%d|%s' % (sum(N.SHORT), money(N.PO_TOTAL)), 'step 2: 3 selected, 5 units, $281.20')


def draft(pg, f):
    f.check(txt(pg, ['po-q0', 'po-q1', 'po-q2', 'po-t']) == '2|2|1|%s' % money(N.PO_TOTAL), 'step 3: PO-3071 lines 2, 2, 1, $281.20')
    t = pgt(pg)
    f.check(all(money(a) in t for a in N.AMTS), 'step 3: line amounts %s' % ', '.join(money(a) for a in N.AMTS))
    f.check('SO-20417' not in t and 'job' not in t.lower(), 'step 3: no job or sales order on the PO')


def opened(pg, f):
    f.check(txt(pg, ['pl-t']) == money(N.PO_TOTAL) and 'Dec 10' in pgt(pg), 'step 4: PO-3071 Open, $281.20, expected Dec 10')


def receiving(pg, f):
    f.check(txt(pg, ['rc-u']) == str(sum(N.SHORT)) and 'STG-1' in pgt(pg), 'step 5: 5 units into STG-1')


def end(pg, f):
    f.check(txt(pg, ['st-u', 't-sh', 'rd-t']) == '%d units|0|%s' % (sum(N.SHORT), money(N.PO_TOTAL)), 'step 6: 5 units in STG-1, 0 short, $281.20')
    f.check(txt(pg, ['oh-0', 'oh-1', 'oh-2']) == '|'.join(str(x) for x in N.OH_AFTER), 'step 6: on hand 3, 2, 2')


PLAN = [('What the open work is short', 'TXV-3T'), ('Pick the lines to buy', money(N.PO_TOTAL)),
        ('A draft PO for review', 'PO-3071'), ('Sent to the vendor', 'Dec 10'),
        ('Receive into the staging bin', 'STG-1'), ('Staged and ready for the job', 'In Stock')]
f = run_all(2, PLAN, ['In Stock', 'STG-1'], extra={'before': {0: start, 1: filtered, 2: selected, 3: draft, 4: opened, 5: receiving}, 'after': end},
            drag=no_typing(2, 'Critical Items'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
