#!/usr/bin/env python3
"""Card 2 (page slot 2) click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/3pl-inventory-software/test_card2.py. The sums are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # noqa: E402  (asserts 240 + 600 + 288 = 1,128, 72 open, On Hand 336, 750, 288)
from tpl_tests import run_all, js, readonly_start, no_typing  # noqa: E402

OH = '|'.join(str(x[3] + x[2]) for x in N.PO2)
REC = '{:,}'.format(N.RECEIVED2)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Receiving', 'start: the receiving screen')
    t = pgt(pg)
    f.check('No PO open' in t, 'start: no PO open before Open PO')
    f.check(not any(x in t for x in (REC, 'RT-1186', 'L-51210', 'S-02-4', 'LV-2611', '288')), 'start: no lines, lots, bins or totals before Open PO')
    readonly_start(pg, f, 'PO-4127')


def opened(pg, f):
    t = pgt(pg)
    f.check(all(x in t for x in ('LN-LAV-8', 'LN-BALM-1', 'LN-CED-5', 'LV-2611', 'LB-2610', 'CS-2611', 'Nov 2028', '288')), 'step 1: 3 lines with lots and expirations, LN-CED-5 288')
    f.check(js(pg, "return !!r.getElementById('b-bin')"), 'step 1: the lip balm has no bin yet (Choose Bin)')


def binned(pg, f):
    f.check('S-02-4' in pgt(pg) and not js(pg, "return !!r.getElementById('b-bin')"), 'step 2: the lip balm is in S-02-4')


def review(pg, f):
    f.check(txt(pg, ['rv-u', 'rv-o']) == '%s|%d' % (REC, N.ORDERED2 - N.RECEIVED2), 'step 3: 240 + 600 + 288 = %s, 72 still open' % REC)
    f.check('RT-1186' not in pgt(pg), 'step 3: nothing posted before Receive Units')


def posted(pg, f):
    f.check(txt(pg, ['oh-0', 'oh-1', 'oh-2', 'rt-u']) == OH + '|' + REC, 'step 4: On Hand %s, %s received' % (OH, REC))
    f.check('Partially Received' in pgt(pg), 'step 4: PO-4127 Partially Received')


def end(pg, f):
    f.check(txt(pg, ['lq-0', 'lq-1', 'lq-2', 'lq-t']) == '240 ea|600 ea|288 ea|%s ea' % REC, 'step 5: labels 240, 600 and 288, %s ea' % REC)


PLAN = [('A client delivery, line by line', '288'), ('Every line gets a bin', 'S-02-4'),
        ('Review before it posts', REC), ('Stock is in the bins', '336'), ('A label for every lot', 'L-51212')]
f = run_all(2, PLAN, [REC, 'L-51210'], extra={'before': {0: start, 1: opened, 2: binned, 3: review, 4: posted}, 'after': end},
            drag=no_typing(2, 'PO-4127'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
