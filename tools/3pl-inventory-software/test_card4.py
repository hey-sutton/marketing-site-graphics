#!/usr/bin/env python3
"""Card 4 (page slot 4) click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/3pl-inventory-software/test_card4.py. The sums are asserted in numbers_check.py first.
This card names the online store (Shopify, the native integration it shows), so the text scan allows that one name;
every other banned word stays banned."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # noqa: E402  (asserts 4 + 3 + 2 = 9, 5 + 3 = 8, 2 + 1 + 1 = 4, 14 - 3 = 11)
import tpl_tests  # noqa: E402
from tpl_tests import run_all, js, testlib  # noqa: E402

assert tpl_tests.BANNED.count('shopify|') == 1
testlib.EXTRA_CLAIMS = re.compile(tpl_tests.BANNED.replace('shopify|', ''))
NU = str(sum(u for _, u in N.NEW4))
SU = str(sum(q for _, q, _ in N.LINES4))
AV = N.BLK4['on_hand'] - sum(q for _, q in N.BLK4['open'])


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Orders', 'start: the orders list')
    t = pgt(pg)
    f.check(txt(pg, ['uf-p', 'nw-n']) == '5|0', 'start: 5 Unfulfilled, nothing new from the store')
    f.check(not any(x in t for x in ('SO-20431', 'SO-20433', 'D. Whitcomb')), 'start: no store orders before Refresh')
    f.check(js(pg, "return r.querySelectorAll('#pg input').length") == 0, 'start: no input fields')


def arrived(pg, f):
    f.check(txt(pg, ['uf-p', 'nw-n', 'nw-u']) == '8|3|%s' % NU, 'step 1: 3 store orders, %s units, 8 Unfulfilled' % NU)


def opened(pg, f):
    f.check(txt(pg, ['so-u']) == SU and 'Shopify' in pgt(pg), 'step 2: SO-20431 %s units from the store' % SU)


def stocked(pg, f):
    f.check(txt(pg, ['av-OG-SWD-2', 'av-OG-BLK-1', 'av-OG-BIB-6']) == '46|11|30', 'step 3: available 46, 11, 30')


def item(pg, f):
    f.check(txt(pg, ['it-oh', 'it-op', 'it-av']) == '14|3|%d' % AV, 'step 4: OG-BLK-1 14 on hand, 3 on open orders, %d available' % AV)


def end(pg, f):
    t = js(pg, "return r.querySelector('.fwin').innerText")
    f.check('ready to pick' in t and 'Unfulfilled' in t and 'Not Started' in t, 'step 5: SO-20431 Unfulfilled, Not Started, ready to pick')


PLAN = [('Store orders arrive as sales orders', 'SO-20431'), ('line by line', 'D. Whitcomb'), ('Every line is in stock', '46'),
        ('Open orders count against stock', str(AV)), ('Ready to pick', 'ready to pick')]
f = run_all(4, PLAN, ['ready to pick', SU], extra={'before': {0: start, 1: arrived, 2: opened, 3: stocked, 4: item}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
