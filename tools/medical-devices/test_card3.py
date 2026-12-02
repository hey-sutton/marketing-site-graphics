#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/medical-devices/test_card3.py. The brief's counts are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts 497 + 3 = 500 tested, 497 received into hold, five logged steps)
from meddev_tests import run_all, js, testlib, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.getElementById('pg').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Work order', 'start: the work orders screen')
    t = pgt(pg)
    f.check('No work order open' in t, 'start: no work order open before the click')
    f.check(not any(x in t for x in ('Routed steps', 'Kit by lot', 'Operator log', '497', 'MH-2210')), 'start: no route, log or results before the click')
    readonly_start(pg, f, 'WO-0412')


def opened(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['r-ord']) == '500', 'step 1: WO-0412 for 500 devices')
    f.check(all(x in t for x in ('Kitting', 'Assembly', 'Testing', 'Labeling', 'Final inspection')), 'step 1: five routed steps')
    f.check('No entries yet' in t, 'step 1: the operator log is empty')


def kitted(pg, f):
    f.check(txt(pg, ['k-0', 'k-1', 'k-2', 'k-3', 'k-4']) == 'MH-2210|TB-0907|CN-3315|FB-1184|LB-0562', 'step 2: five components kitted, each by lot')
    f.check(txt(pg, ['lg-0']) == 'J. Moreno', 'step 2: kitting logged with its operator')


def signed(pg, f):
    f.check(txt(pg, ['a-op', 'a-tm']) == 'R. Alvarez|Dec 2, 10:18', 'step 3: assembly signed by R. Alvarez at 10:18')
    t = pgt(pg)
    f.check(all(x in t for x in ('MH-2210', 'TB-0907', 'CN-3315', 'FB-1184')), 'step 3: the lots used appear')


def tested(pg, f):
    f.check(txt(pg, ['t-tst', 't-pas', 't-fail']) == '500|497|3', 'step 4: 500 tested, 497 pass, 3 fail')


def end(pg, f):
    f.check(txt(pg, ['t-rcv']) == '497', 'step 5: 497 received into hold')
    f.check(txt(pg, ['lg-0', 'lg-1', 'lg-2', 'lg-3', 'lg-4']) == 'J. Moreno|R. Alvarez|M. Chen|D. Okafor|S. Patel', 'step 5: the log shows five steps with their operators')
    n = js(pg, "return r.querySelectorAll('.lg .row:not(.h)').length")
    f.check(n == 5, 'step 5: five log rows, each with operator, time and lots (%d)' % n)


PLAN = [('A lot run as a work order', 'Final inspection'), ('Components kitted by lot', 'CN-3315'),
        ('Signed by the operator', 'R. Alvarez'), ('A test result against the lot', '497'),
        ('The record the lot leaves', 'FG-HOLD')]
f = run_all(3, PLAN, ['497', 'S. Patel'], extra={'before': {0: start, 1: opened, 2: kitted, 3: signed, 4: tested}, 'after': end},
            drag=no_typing(3, 'WO-0412'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
