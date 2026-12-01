#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/candy-confectionery/test_card3.py. The brief's sums are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts 300.0 + 150.0 = 450.0, 1,000.0 less 450.0 = 550.0, 1,190 shipped, 410 on hand)
from candy_tests import run_all, js, testlib, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Lot search', 'start: the lot search')
    t = js(pg, "return r.getElementById('pg').innerText")
    f.check(js(pg, "return r.querySelectorAll('.nd,.vr').length") == 0, 'start: an empty trace')
    f.check(not any(x in t for x in ('B-0211', '1,000.0', '450.0', '1,190')), 'start: no batches, weights or packs before the search')
    readonly_start(pg, f, 'CHOC-D-4417')


def found(pg, f):
    f.check(txt(pg, ['t-rc', 't-us', 't-oh']) == '1,000.0 kg|450.0 kg|550.0 kg', 'step 1: received 1,000.0, used 450.0, on hand 550.0 kg')
    t = testlib.win_text(pg)
    f.check(all(x in t for x in ('B-0211', 'B-0214', '300.0 kg', '150.0 kg')), 'step 1: B-0211 300.0 kg and B-0214 150.0 kg')


def packs(pg, f):
    t = js(pg, "return r.getElementById('pg').innerText")
    f.check('1,000 made' in t and '600 made' in t, 'step 2: 1,000 assortment boxes and 600 bags')
    f.check(t.count('milk, soy') == 2 and 'Allergen record' in t, 'step 2: the allergen record "milk, soy" on each pack')


def end(pg, f):
    t = testlib.win_text(pg)
    f.check(all(x in t for x in ('SO-5102', 'B-0211', 'CHOC-D-4417', '400 assortment boxes')), 'step 4: Mercer Gifts SO-5102, 400 boxes, B-0211, back to CHOC-D-4417')
    f.check('compliant' not in t.lower(), 'wording: allergen record, never allergen compliant')


def custs(pg, f):
    f.check(txt(pg, ['t-sh', 't-po']) == '1,190|410', 'step 3: 1,190 packs shipped, 410 on hand')
    f.check(js(pg, "return [].map.call(r.querySelectorAll('.nd.ac em'),function(e){return e.textContent}).join(',')") == '400,340,450', 'step 3: Mercer Gifts 400, web store 340, Harbor Candy Co 450')
    t = testlib.win_text(pg)
    f.check('260 on hand' in t and '150 on hand' in t, 'step 3: 260 boxes and 150 bags on hand')
    f.check(js(pg, "return r.querySelectorAll('#fl svg path').length") == 7, 'step 3: seven links drawn in the trace')


PLAN = [('Search a chocolate lot', 'B-0214'), ('Every batch that used it', 'milk, soy'),
        ('Packs, customers and allergen records', 'Harbor Candy Co'), ('Trace an order back to the lot', 'SO-5102')]
f = run_all(3, PLAN, ['SO-5102', 'CHOC-D-4417'], extra={'before': {0: start, 1: found, 2: packs, 3: custs}, 'after': end},
            drag=no_typing(3, 'CHOC-D-4417'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
