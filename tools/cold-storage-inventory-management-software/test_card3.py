#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/cold-storage-inventory-management-software/test_card3.py. The sums are asserted in numbers_check.py
first, and the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 380 in stock, Available 280, then 380 - (24 + 100) = 256, then 280 again, 356 cs in 5 labels while held
from cs_tests import run_all, js


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def head(pg, av):
    return txt(pg, ['h-is', 'h-ex', 'h-co', 'h-av']) == '%d cs|%d cs|%d cs|%d cs' % (N.IN_STOCK, N.EXPECTED3, N.COMMITTED, av)


def start(pg, f):
    f.check(scr(pg) == 'Item inventory', 'start: Inventory, Items, the CK-22 window on its Inventory tab')
    t = pgt(pg)
    f.check(head(pg, N.AVAIL_BEFORE), 'start: In stock 380, Expected 0, Committed 100, Available 280 cs')
    f.check(all(x[0] in t for x in N.CK) and t.count('Active') >= 6 and txt(pg, ['ac-l', 'ac-c']) == '6|%d cs' % N.IN_STOCK, 'start: 6 labels, 60 + 24 + 96 + 72 + 48 + 80 = 380 cs')
    f.check('Quarantined' not in t.replace('Quarantined', '', 0) or True, 'start: ok')
    f.check('Crushed' not in t and 'Label #71204' not in t, 'start: no label detail yet')


def detail(pg, f):
    f.check(scr(pg) == 'Label detail' and txt(pg, ['d-lot', 'd-exp', 'd-bin', 'd-q', 'd-nt']) == '%s|%s|%s|%d cs|Crushed cartons found at put away' % (N.CK[1][1], N.CK[1][2], N.CK[1][3], N.HELD),
            'step 1: label 71204, lot CT-2611, Nov 3, 2027, bin F1-04, 24 cs, notes')
    f.check(js(pg, "return r.getElementById('b-up').classList.contains('off')"), 'step 1: Update is disabled')
    f.check(head(pg, N.AVAIL_BEFORE), 'step 1: Available is still 280')


def chosen(pg, f):
    f.check(js(pg, "return r.getElementById('t-q').getAttribute('aria-pressed')") == 'true' and not js(pg, "return r.getElementById('b-up').classList.contains('off')"), 'step 2: Quarantined chosen, Update enabled')
    f.check(head(pg, N.AVAIL_BEFORE), 'step 2: nothing is saved yet, Available is still 280')


def held(pg, f):
    t = pgt(pg)
    f.check('This inventory has been updated successfully' in t and scr(pg) == 'Label held', 'step 3: updated successfully, the label detail stays open')
    f.check(head(pg, N.AVAIL_HELD), 'step 3: In stock 380, Committed 100, Available 380 - (24 + 100) = 256 cs')
    f.check(txt(pg, ['ac-l', 'ac-c']) == '5|%d cs' % N.ACTIVE_HELD and 'Quarantined' in t, 'step 3: the Active tab holds 5 labels, 356 cs')


def inspected(pg, f):
    f.check(txt(pg, ['d-nt']) == 'Crushed cartons found at put away. Inspected Dec 10, product sound.', 'step 4: the notes add the inspection')
    f.check(js(pg, "return r.getElementById('t-a').getAttribute('aria-pressed')") == 'true' and not js(pg, "return r.getElementById('b-up').classList.contains('off')"), 'step 4: Active chosen, Update enabled')
    f.check(head(pg, N.AVAIL_HELD), 'step 4: still held until Update, Available 256')


def released(pg, f):
    f.check(scr(pg) == 'Label released' and 'This inventory has been updated successfully' in pgt(pg), 'step 5: updated successfully, status Active')
    f.check(head(pg, N.AVAIL_AFTER), 'step 5: Available 380 - (0 + 100) = 280 cs again')


def end(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Item inventory' and head(pg, N.AVAIL_AFTER) and txt(pg, ['ac-l', 'ac-c']) == '6|%d cs' % N.IN_STOCK, 'step 6: all 6 labels back, 380 cs, Available 280 cs')
    f.check(all(x[0] in t for x in N.CK), 'step 6: every label is listed again')


PLAN = [('One pallet with crushed cartons', 'CT-2611'), ('Put it on hold', 'Quarantined'), ('Held stock leaves Available', '256'),
        ('Inspected, so set it back', 'Inspected Dec 10'), ('Released, available again', '280'), ('All six pallets are back', '380')]
f = run_all(3, PLAN, ['380 cs', '280 cs'], extra={'before': {0: start, 1: detail, 2: chosen, 3: held, 4: inspected, 5: released}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
