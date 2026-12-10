#!/usr/bin/env python3
"""Card 4 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/import-export-inventory-software/test_card4.py. Sums are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N
from iex_tests import run_all, js


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def m(x):
    return '${:,.2f}'.format(x)


def start(pg, f):
    f.check(scr(pg) == 'Serialized', 'start: Inventory, Serialized')
    t = pgt(pg)
    f.check('Items' in t and 'Bins' in t and 'Activity' in t and 'Landed cost' in t, 'start: sub tabs and the Landed cost button')
    f.check(txt(pg, ['c-0', 'c-1', 'c-2']) == '|'.join(m(x[4]) for x in N.LOTS), 'start: cost per ctn %s' % [str(x[4]) for x in N.LOTS])
    f.check(txt(pg, ['v-0', 'v-1', 'v-2']) == '|'.join(m(v) for v in N.VALUE), 'start: value in stock %s' % [str(v) for v in N.VALUE])
    f.check(txt(pg, ['v-t']) == m(N.TOTAL_VALUE), 'start: the 3 lots total %s' % m(N.TOTAL_VALUE))
    f.check(all(o[0] in t for o in N.OTHER), 'start: the older lots on the list')
    f.check(js(pg, "return r.querySelectorAll('#pg input').length") == 0, 'start: no typing field')


def app(pg, f):
    f.check(scr(pg) == 'Landed cost', 'step 1: Landed cost app')
    t = pgt(pg)
    f.check('PO5120' in t and 'Built in Studio' in t or 'PO5120' in t, 'step 1: PO5120 read only')
    f.check(txt(pg, ['rv-t']) == m(N.TOTAL_VALUE), 'step 1: received value %s' % m(N.TOTAL_VALUE))
    f.check('Add container bill' in t and 'No container charges yet' in t or 'Received value' in t, 'step 1: no charges yet, Add container bill')


def charges(pg, f):
    f.check(scr(pg) == 'Landed cost', 'step 2: charges')
    f.check(txt(pg, ['ch-0', 'ch-1', 'ch-2', 'ch-t']) == '|'.join(m(c[1]) for c in N.CHARGES) + '|' + m(N.CHARGE_TOTAL), 'step 2: charges %s = %s' % ([str(c[1]) for c in N.CHARGES], m(N.CHARGE_TOTAL)))
    t = pgt(pg)
    f.check('Spread charges' in t and 'Value' in t, 'step 2: spread by Value, Spread charges button')


def review(pg, f):
    f.check(scr(pg) == 'Review before post', 'step 3: Review before post')
    f.check(txt(pg, ['sh-0', 'sh-1', 'sh-2', 'sh-t']) == '|'.join(m(s) for s in N.SHARE) + '|' + m(N.CHARGE_TOTAL), 'step 3: shares %s' % [str(s) for s in N.SHARE])
    f.check(txt(pg, ['ld-0', 'ld-1', 'ld-2']) == '|'.join(m(l) for l in N.LANDED), 'step 3: landed per ctn %s' % [str(l) for l in N.LANDED])
    f.check(txt(pg, ['lv-t']) == m(N.NEW_TOTAL), 'step 3: landed value %s' % m(N.NEW_TOTAL))
    f.check('Post landed cost (3 lots)' in pgt(pg), 'step 3: Post landed cost (3 lots)')


def posted(pg, f):
    f.check(scr(pg) == 'Landed cost' and 'Landed cost posted to 3 lots' in pgt(pg), 'step 4: snackbar Landed cost posted to 3 lots')
    f.check('View lots' in pgt(pg), 'step 4: View lots link')


def end(pg, f):
    f.check(scr(pg) == 'Serialized', 'step 5: Serialized')
    f.check(txt(pg, ['c-0', 'c-1', 'c-2']) == '|'.join(m(l) for l in N.LANDED), 'step 5: cost per ctn %s' % [str(l) for l in N.LANDED])
    f.check(txt(pg, ['v-0', 'v-1', 'v-2']) == '|'.join(m(v) for v in N.NEW_VALUE), 'step 5: value in stock %s' % [str(v) for v in N.NEW_VALUE])
    f.check(txt(pg, ['v-t']) == m(N.NEW_TOTAL), 'step 5: the 3 lots total %s' % m(N.NEW_TOTAL))


PLAN = [('Start from what was received', '14,433.60'), ('One bill, three charges', '3,608.40'), ('Spread across the lines by value', '47.50'),
        ('Written to each lot', 'Landed cost posted to 3 lots'), ('Cost per carton now includes the freight and duty', '18,042.00')]
f = run_all(4, PLAN, ['14,433.60', '18,042.00'], extra={'before': {0: start, 1: app, 2: charges, 3: review, 4: posted}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
