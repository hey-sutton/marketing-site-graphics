#!/usr/bin/env python3
"""Card 2 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/wholesale-inventory-software/test_card2.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 1,284 + 316 + 42 + 7 = 1,649, 1,281 + 3 = 1,284, 777.60 + 420.00 + 211.20 = 1,408.80
from wis_tests import run_all, js, readonly_start, no_typing


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


ALL = sum(x[1] for x in N.IMPORT)


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Import', 'start: the import screen')
    t = pgt(pg)
    f.check('No records loaded' in t and not any(x in t for x in ('{:,}'.format(ALL), '1,284', 'Needs Review', 'SO-10501')), 'start: nothing loaded before Load Records')
    readonly_start(pg, f, 'QuickBooks Enterprise')


def loaded(pg, f):
    f.check(txt(pg, ['r-all', 'r-rdy', 'r-rv', 'it-r']) == '{:,}|{:,}|{}|{:,}'.format(ALL, ALL - N.ITEMS_REVIEW, N.ITEMS_REVIEW, N.ITEMS_READY), 'step 1: 1,649 records, 1,646 ready, 3 need review, items 1,281 ready')


def reviewed(pg, f):
    f.check(txt(pg, ['r-rdy', 'r-rv', 'it-r']) == '{:,}|0|{:,}'.format(ALL, N.ITEMS_READY + N.ITEMS_REVIEW), 'step 2: 1,281 + 3 = 1,284 items ready, 0 need review')
    f.check(pgt(pg).count('Case') >= 3, 'step 2: the 3 items take cs from their QuickBooks unit')


def imported(pg, f):
    t = pgt(pg)
    f.check('SO-10501' in t and money(sum(q * p for _, q, p in N.INV)) in t and 'Fulfilled' in t, 'step 3: SO-10501 Fulfilled, $1,408.80, ready to invoice')


def review(pg, f):
    want = '|'.join(money(q * p) for _, q, p in N.INV) + '|' + money(sum(q * p for _, q, p in N.INV))
    f.check(txt(pg, ['iv-0', 'iv-1', 'iv-2', 'iv-t']) == want, 'step 4: 777.60 + 420.00 + 211.20 = $1,408.80')
    t = pgt(pg)
    f.check('Draft' in t and 'Clinics B' in t, 'step 4: a draft invoice on the imported price list Clinics B')


def end(pg, f):
    f.check(txt(pg, ['iv-q', 'iv-t']) == '10501|' + money(sum(q * p for _, q, p in N.INV)), 'step 5: QuickBooks invoice 10501, $1,408.80')
    f.check('Recorded' in pgt(pg), 'step 5: the invoice is Recorded')


PLAN = [('Everything comes across for review', '{:,}'.format(ALL)), ('Fix the gaps before import', '1,284'),
        ('Operations move to Sutton', 'SO-10501'), ('Review before it posts', '$1,408.80'),
        ('The invoice lands in QuickBooks', '10501')]
f = run_all(2, PLAN, ['$1,408.80', 'Recorded'], extra={'before': {0: start, 1: loaded, 2: reviewed, 3: imported, 4: review}, 'after': end},
            drag=no_typing(2, 'QuickBooks Enterprise'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
