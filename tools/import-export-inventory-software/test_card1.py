#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/import-export-inventory-software/test_card1.py. The sums are asserted in numbers_check.py first, and
the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 590 ordered, 426 received, 164 open, 90 + 60 = 150, 38 + 96 = 134
from iex_tests import run_all, js, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Receiving', 'start: the receiving screen')
    t = pgt(pg)
    f.check(not any(x in t for x in (str(N.ORDERED), str(N.RECEIVED), 'BF-2611A', 'MG-12S', 'Not loaded')), 'start: nothing from inside PO-5120 before Find PO')
    readonly_start(pg, f, 'PO-5120')


def found(pg, f):
    f.check(txt(pg, ['t-ord', 't-rcv']) == '%d|%d' % (N.ORDERED, N.RECEIVED), 'step 1: 590 ordered, 426 counted')
    t = pgt(pg)
    f.check('24 short' in t and 'Not loaded' in t, 'step 1: MG-12S 24 short, PL-10W not loaded')


def lots(pg, f):
    f.check(txt(pg, ['t-lot']) == str(sum(l[2] for l in N.LOTS)), 'step 2: 180 + 96 + 90 + 60 = 426 in lots')
    t = pgt(pg)
    f.check(all(l[1] in t and l[3] in t for l in N.LOTS), 'step 2: every lot with its bin')


def review(pg, f):
    f.check(txt(pg, ['t-rcv', 't-open']) == '%d|%d' % (N.RECEIVED, sum(N.OPEN)), 'step 3: 426 into stock, 164 stay open')
    f.check('Receive Units (%d)' % N.RECEIVED in pgt(pg), 'step 3: the primary button carries the count')


def posted(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['t-rcv', 't-open']) == '%d|%d' % (N.RECEIVED, sum(N.OPEN)) and 'In Progress' in t and 'Partially Received' not in t and 'Completed' in t, 'step 4: RT-3307 Completed, receiving In Progress, 164 open')


def end(pg, f):
    f.check(txt(pg, ['i-oh', 'i-in']) == '%d|%d' % (N.MG12S_BEFORE + 96, 120 - 96), 'step 5: MG-12S On Hand 134, Incoming 24')
    t = pgt(pg)
    f.check(t.index('BF-2534') < t.index('BF-2610'), 'step 5: lots oldest first')


PLAN = [('One container, one PO', str(N.ORDERED)), ('Every lot gets a bin', 'BF-2611B'),
        ('Review before it posts', 'Receive Units (426)'), ('Received, and the rest stays open', 'In Progress'),
        ('Stock and incoming update', '134')]
f = run_all(1, PLAN, ['134', 'PO-5120'], extra={'before': {0: start, 1: found, 2: lots, 3: review, 4: posted}, 'after': end},
            drag=no_typing(1, 'PO-5120'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
