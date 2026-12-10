#!/usr/bin/env python3
"""Card 4 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/cold-storage-inventory-management-software/test_card4.py. The sums are asserted in numbers_check.py
first, and the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts ages 15, 36 and 57 days, 48 - 18 = 30 cs left, 30 + 18 = 48 cs
from cs_tests import run_all, js


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    f.check(scr(pg) == 'Serialized', 'start: Inventory, Serialized, Active tab')
    t = pgt(pg)
    first = txt(pg, ['r0', 'r1', 'r2'])
    f.check(first == '|'.join(N.DEFAULT_ORDER[:3]), 'start: newest label first (%s)' % first)
    rows = js(pg, "return [].map.call(r.querySelectorAll('#pg .row:not(.h)'),function(e){return e.querySelector('[id^=r]').textContent})")
    f.check(rows[-3:] == ['71452', '71437', '71411'], 'start: the three turkey labels are 71452, 71437 and 71411')
    ages = js(pg, "return [].map.call(r.querySelectorAll('#pg .row:not(.h) [id^=a]'),function(e){return e.textContent}).slice(-3)")
    f.check(ages == ['15', '36', '57'], 'start: ages 15, 36 and 57 days (%s)' % ages)
    f.check(all(h in t for h in ('Label #', 'Lot number', 'Expiration date', 'Bin', 'Age in days', 'Qty in stock', 'Status')) and 'Split' not in t, 'start: the label columns, no split yet')


def sorted_(pg, f):
    f.check(txt(pg, ['r0', 'r1', 'r2']) == '71411|71437|71452' and txt(pg, ['a0', 'a1', 'a2']) == '57|36|15', 'step 1: sorted by Age in days, oldest first: 71411 (57), 71437 (36), 71452 (15)')
    f.check(txt(pg, ['r0']) == '71411' and 'TK-2610' in pgt(pg) and 'F3-01' in pgt(pg), 'step 1: the oldest pallet is lot TK-2610 in bin F3-01')


def detail(pg, f):
    f.check(scr(pg) == 'Label detail' and txt(pg, ['d-lot', 'd-exp', 'd-bin', 'd-q']) == 'TK-2610|Oct 28, 2027|F3-01|%d cs' % N.OLDEST[5], 'step 2: label 71411, lot TK-2610, Oct 28, 2027, bin F3-01, 48 cs')
    f.check('Split' in pgt(pg), 'step 2: Split is in the actions menu')


def split(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Split inventory' and txt(pg, ['s-src', 's-q', 's-b']) == '%d cs||' % N.OLDEST[5], 'step 3: Split inventory, 48 cs on 71411, quantity and bin empty')
    f.check('Save & print' in t and js(pg, "return r.getElementById('b-sv').classList.contains('off')"), 'step 3: Save & print is disabled until the new label is filled in')


def filled(pg, f):
    f.check(txt(pg, ['s-q', 's-b']) == '%d|%s' % (N.SPLIT, N.NEW_BIN) and not js(pg, "return r.getElementById('b-sv').classList.contains('off')"), 'step 4: quantity 18, bin DK-02, Save & print enabled')


def done(pg, f):
    f.check(txt(pg, ['n-old', 'n-new', 'n-no']) == '%d cs|%d cs|%s' % (N.LEFT4, N.SPLIT, N.NEW_LABEL), 'step 5: 71411 holds 30 cs, new label 71463 holds 18 cs')
    f.check(txt(pg, ['lb-n', 'lb-q', 'lb-lot', 'lb-bin', 'lb-exp']) == '%s|%d cs|TK-2610|%s|Oct 28, 2027' % (N.NEW_LABEL, N.SPLIT, N.NEW_BIN), 'step 5: printed label 71463, 18 cs, lot TK-2610, bin DK-02, expires Oct 28, 2027')
    f.check(N.LEFT4 + N.SPLIT == N.OLDEST[5] and 'Split from #71411' in pgt(pg), 'step 5: 30 + 18 = 48, Split from #71411')


def end(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Adjustments' and txt(pg, ['j-0', 'j-1', 'jr-0', 'jr-1']) == 'ADJ-0190|ADJ-0189|Split in|Split out', 'step 6: ADJ-0190 Split in, ADJ-0189 Split out')
    f.check(t.count('Completed') >= 2 and t.count('D. Okafor') >= 2 and 'Label 71463, 18 cs' in t and 'Label 71411, 18 cs' in t, 'step 6: both Completed by D. Okafor, 18 cs')


PLAN = [('The oldest pallet comes first', '57'), ('48 cases, and the order needs 18', 'TK-2610'), ('Break the pallet', 'Save only'),
        ('18 cases to the dock bin', 'DK-02'), ('The new label keeps lot and expiration', N.NEW_LABEL), ('Split out and split in are logged', 'ADJ-0190')]
f = run_all(4, PLAN, ['ADJ-0190', 'ADJ-0189', 'Split out'], extra={'before': {0: start, 1: sorted_, 2: detail, 3: split, 4: filled, 5: done}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
