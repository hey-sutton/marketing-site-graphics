#!/usr/bin/env python3
"""Card 1 (page slot 1) click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/3pl-inventory-software/test_card1.py. The sums are asserted in numbers_check.py first."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # noqa: E402  (asserts 18 + 24 + 40 = 82, 40 + 16 + 48 = 104, 40 + 48 = 88, 82 + 48 = 130)
import tpl_tests  # noqa: E402
from tpl_tests import run_all, js, readonly_start, no_typing, testlib  # noqa: E402

# transfer order status words are not verified (product-patterns D lists none), so card 1 shows none
testlib.EXTRA_CLAIMS = re.compile(tpl_tests.BANNED + r'|\bDraft\b|\bRecorded\b|\bPosted\b')

BT = sum(q for _, q in N.BIN1)
OH = sum(q for _, q in N.PAD1)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Locations', 'start: the locations screen')
    t = pgt(pg)
    f.check('No bin open' in t, 'start: no bin open before Open Bin')
    f.check(not any(x in t for x in ('SLT-PAD-1', 'TO-0318', str(BT), str(OH))), 'start: no items or totals before Open Bin')
    readonly_start(pg, f, 'SLT-05-02')


def binned(pg, f):
    f.check(txt(pg, ['b-tot', 'b-pad']) == '%d|40' % BT, 'step 1: SLT-05-02 holds 18 + 24 + 40 = %d ea' % BT)


def item(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['i-oh']) == str(OH) and all(x in t for x in ('SLT-05-02', 'SLT-05-03', 'REC-01')), 'step 2: On Hand 40 + 16 + 48 = %d across three bins' % OH)


def draft(pg, f):
    f.check(txt(pg, ['t-q']) == str(N.MOVE1) and 'TO-0318' in js(pg, "return r.querySelector('.fwin').innerText"), 'step 3: TO-0318, transfer of 48 ea')


def review(pg, f):
    f.check(txt(pg, ['r-from', 'r-to', 'r-oh']) == '48 to 0|40 to 88|%d' % OH, 'step 4: REC-01 48 to 0, SLT-05-02 40 to 88, On Hand %d' % OH)


def end(pg, f):
    f.check(txt(pg, ['b-tot', 'b-pad']) == '%d|%d' % (BT + N.MOVE1, 40 + N.MOVE1), 'step 5: SLT-05-02 holds 130 ea, 88 pads')
    f.check('TO-0318' in pgt(pg), 'step 5: TO-0318 posted')


PLAN = [('One client, one bin', 'SLT-TNT-2'), ('On hand, bin by bin', 'REC-01'), ('A transfer order, prefilled', 'TO-0318'),
        ('Review before it posts', '40 to 88'), ('The client bin is up to date', '130')]
f = run_all(1, PLAN, ['130', 'TO-0318'], extra={'before': {0: start, 1: binned, 2: item, 3: draft, 4: review}, 'after': end},
            drag=no_typing(1, 'SLT-05-02'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
