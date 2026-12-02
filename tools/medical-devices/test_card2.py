#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/medical-devices/test_card2.py. The brief's sums are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts rev E 1,274, rev F 1,299, difference 25, kit 2,768 cents)
from meddev_tests import run_all, js, testlib, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.getElementById('pg').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'BOM', 'start: the BOM screen')
    t = pgt(pg)
    f.check('No BOM open' in t, 'start: no BOM open before Open BOM')
    f.check(not any(x in t for x in ('$', 'Housing assembly', 'WO-0398', 'WO-0412', 'KT-410 BOM')), 'start: no levels, costs or builds before Open BOM')
    readonly_start(pg, f, 'IS-200')


def opened(pg, f):
    t = pgt(pg)
    f.check(all(x in t for x in ('Housing assembly', 'Tubing set', 'Label and packaging', 'Labor')), 'step 1: the BOM in levels')
    f.check('$' not in t, 'step 1: no cost before the roll up')


def compared(pg, f):
    f.check(txt(pg, ['e-tub', 'f-tub', 'e-tot', 'f-tot', 'd-tot']) == '$2.86|$3.11|$12.74|$12.99|+$0.25', 'step 2: tubing $2.86 to $3.11, $12.74 against $12.99, +$0.25')
    f.check(js(pg, "return r.querySelectorAll('.cmp .row.chg').length") == 1, 'step 2: exactly one line changes')
    f.check('WO-0398' not in pgt(pg), 'step 2: no builds before Show builds')


def built(pg, f):
    f.check(txt(pg, ['b-e', 'b-f']) == 'WO-0398|WO-0412', 'step 3: rev E WO-0398, rev F WO-0412')


def rolled(pg, f):
    f.check(txt(pg, ['lv-0', 'lv-1', 'lv-2', 'lv-3', 'c-dev']) == '$5.60|$3.11|$1.18|$3.10|$12.99', 'step 4: $5.60 + $3.11 + $1.18 + $3.10 = $12.99 per device')


def end(pg, f):
    f.check(txt(pg, ['k-0', 'k-1', 'k-2', 'k-tot']) == '$25.48|$1.80|$0.40|$27.68', 'step 5: kit $25.48 + $1.80 + $0.40 = $27.68')


PLAN = [('A device built in levels', 'Tubing set'), ('Compare two revisions', '$12.99'),
        ('Builds made to each revision', 'WO-0398'), ('Cost per level, per device', '$5.60'),
        ('A kit that combines two devices', '$27.68')]
f = run_all(2, PLAN, ['$27.68', '$25.48'], extra={'before': {0: start, 1: opened, 2: compared, 3: built, 4: rolled}, 'after': end},
            drag=no_typing(2, 'IS-200'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
