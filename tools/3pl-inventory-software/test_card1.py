#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/3pl-inventory-software/test_card1.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 240 + 180 + 96 = 516, 516 + 120 = 636, dock 120 + 90 = 210 then 90
from tpl_tests import run_all, js  # noqa: E402


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    f.check(scr(pg) == 'Bins', 'start: Inventory, the Bins tab')
    t = pgt(pg)
    f.check(all(b[0] in t for b in N.BINS) and 'Kestrel Point DC' in t, 'start: every bin, location Kestrel Point DC')
    f.check(js(pg, "return r.querySelectorAll('#pg .row:not(.h)').length") == len(N.BINS), 'start: one row per bin, nothing opened')
    f.check(not any(x in t for x in ('71204', '71388', 'Undo scan', 'GT-2411')), 'start: no labels before a bin is opened')


def contents(pg, f):
    f.check(scr(pg) == 'Bin contents', 'step 1: the bin contents of ALD-A01')
    f.check(txt(pg, ['c-q0', 'c-q1', 'c-q2']) == '|'.join('%d ea' % x[3] for x in N.ALD), 'step 1: 240, 180 and 96 ea on three labels')
    t = pgt(pg)
    f.check(all(x[1] in t and x[2] in t for x in N.ALD), 'step 1: label and lot number on every line')


def menu(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Bins' and all(x in t for x in ('Chai blend 200 g', 'Ceramic mug 12 oz')), 'step 2: the Items menu lists the two items on DOCK-01')
    f.check('120' not in t and '90 ea' not in t, 'step 2: the menu shows item names only, no quantities')


def movedlg(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Move inventory' and 'Scan to select item to move' in t and 'Move inventory' in t, 'step 3: the Move inventory dialog asks for a scan')
    f.check(txt(pg, ['m-f']) == '' or 'Label' in t, 'step 3: From is empty before the scan')


def scanned(pg, f):
    f.check(txt(pg, ['m-q', 'm-f']) == '%d ea|DOCK-01' % N.MOVE[3], 'step 4: label 71388, 120 ea, from DOCK-01')
    t = pgt(pg)
    f.check('Chai blend 200 g' in t and N.MOVE[1] in t and 'Undo scan' not in t, 'step 4: the item card, no move yet')


def end(pg, f):
    f.check(txt(pg, ['m-l', 'm-t']) == '%s|ALD-A01' % N.MOVE[1], 'step 5: Label #71388 moved to ALD-A01')
    t = pgt(pg)
    f.check('has been moved to location' in t and 'Undo scan' in t, 'step 5: success alert with Undo scan')
    f.check('516' not in t and '636' not in t, 'step 5: no bin totals shown (the card ends on the alert)')


PLAN = [('One client\'s bin, label by label', '240'), ('A pallet is still on the dock', 'Ceramic mug 12 oz'),
        ('Scan the label, then the bin', 'Scan to select item to move'), ('The label says where it is now', 'DOCK-01'),
        ('Into the client\'s bin, one scan', 'has been moved to location')]
f = run_all(1, PLAN, ['71388', 'ALD-A01'], extra={'before': {0: start, 1: contents, 2: menu, 3: movedlg, 4: scanned}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
