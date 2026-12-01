#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/candy-confectionery/test_card2.py. The brief's sums are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts 600.0 less 150.0 = 450.0 and 450.0 x $9.20 = $4,140.00)
from candy_tests import run_all, js, testlib, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Run check', 'start: the run check')
    t = js(pg, "return r.getElementById('pg').innerText")
    f.check(js(pg, "return r.querySelectorAll('.rc .row:not(.h)').length") == 0, 'start: the table is empty')
    f.check(not any(x in t for x in ('600.0', '150.0', '450.0', 'Short')), 'start: no need, stock or shortage before the check')
    readonly_start(pg, f, 'Jan 8')


def checked(pg, f):
    t = testlib.win_text(pg)
    f.check(all(x in t for x in ('600.0 kg', '150.0 kg', '5,000', '5,500', '60,000', '40,000', '30,000, Jan 5')), 'step 1: need and free now for chocolate, gift boxes and wrappers')
    f.check(js(pg, "return r.querySelectorAll('.rc .ch.c-ok').length") == 2, 'step 1: gift boxes and wrappers covered')


def late(pg, f):
    f.check(txt(pg, ['st-ch']) == 'Short 450.0 kg', 'step 2: dark chocolate turns red, short 450.0 kg')
    f.check(js(pg, "return r.querySelector('.rc .row.ch').classList.contains('bad')"), 'step 2: the chocolate row is red')


def detail(pg, f):
    f.check(txt(pg, ['d-0', 'd-1', 'd-2', 'd-3']) == '250.0 kg|100.0 kg|150.0 kg|600.0 kg', 'step 3: on hand 250.0, committed 100.0, free 150.0, need 600.0 kg')
    f.check('Jan 12' in testlib.win_text(pg), 'step 3: the Jan 12 arrival is listed')


def end(pg, f):
    f.check(txt(pg, ['po-tot', 'g-tot']) == '$4,140.00|600.0 kg', 'step 4: PO-2231 450.0 kg at $9.20 = $4,140.00, 150.0 + 450.0 = 600.0 kg')
    t = testlib.win_text(pg)
    f.check('Jan 6' in t and 'Covered' in t, 'step 4: arrives Jan 6, the gap closes')


PLAN = [('Check the run before it is scheduled', 'Dark chocolate'), ('Chocolate lands after the run', 'Short 450.0 kg'),
        ('See stock and arrival dates', '250.0 kg'), ('One step raises the order', '$4,140.00')]
f = run_all(2, PLAN, ['$4,140.00', 'PO-2231', 'Jan 6'], extra={'before': {0: start, 1: checked, 2: late, 3: detail}, 'after': end},
            drag=no_typing(2, 'Jan 8'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
