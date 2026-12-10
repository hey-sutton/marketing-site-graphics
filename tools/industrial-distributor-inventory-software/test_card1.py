#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/industrial-distributor-inventory-software/test_card1.py. The sums are asserted in numbers_check.py first,
and the expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 120 + 90 = 210, 60 x 7.40 + 12 x 18.90 = $670.80, 72 units picked
from ids_tests import run_all, js, testlib
from playwright.sync_api import sync_playwright


def money(x):
    return '${:,.2f}'.format(x)


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    f.check(scr(pg) == 'Alias items', 'start: Inventory, Items, the Alias items tab')
    t = pgt(pg)
    f.check(all(a[0] in t and a[2] in t for a in N.ALIASES), 'start: the three alias items and their fulfillment items')
    f.check(not any(x in t for x in (money(N.TOTAL1), 'SO-30418', 'Fully available', 'Auto pick')), 'start: nothing from the order yet')


def item_screen(f):
    """The stocked item screen is replaced by the order two seconds after step 1 (the next prompt is on the order), so it is read
    right after the click."""
    with sync_playwright() as p:
        b = testlib.browser(p)
        pg, errs = testlib.open_card(b, 1, 1300, 604)
        pg.locator('#cv').scroll_into_view_if_needed()
        pg.locator('#cv .mtg [data-m="try"]').click()
        pg.wait_for_timeout(1700)
        pg.locator('#cv .hint').first.click()
        pg.wait_for_timeout(500)
        f.check(scr(pg) == 'Item' and txt(pg, ['i-oh', 'i-al', 'i-bt']) == '%d|2|%d' % (N.ON_HAND_BRG, N.ON_HAND_BRG), 'step 1: BRG-6205-2RS, 120 + 90 = 210 in stock, 2 aliases')
        t = pgt(pg)
        f.check('CRM-6205' in t and '6205-2RSH' in t and 'CRM-B52' not in t and 'fulfill the order' in t, 'step 1: the two aliases and the tooltip text')
        f.check(not errs, 'step 1: no page errors')
        pg.close()
        b.close()


def search(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Search items' and 'CRM-6205' in t and 'CRM-B52' in t and 'Add items (2)' in t, 'step 2: Search items with CRM- finds both numbers, Add items (2)')
    f.check('No items yet' in t, 'step 2: the draft order has no lines yet')


def lines(pg, f):
    f.check(txt(pg, ['q-0', 'q-1', 'a-0', 'a-1', 't-u', 't-tot']) == '60 ea|12 ea|%s|%s|%d|%s' % (money(N.AMT1[0]), money(N.AMT1[1]), N.UNITS1, money(N.TOTAL1)), 'step 3: 60 x 7.40 = $444.00, 12 x 18.90 = $226.80, 72 units, $670.80')
    f.check(pgt(pg).count('Fully available') == 2, 'step 3: both lines Fully available')


def saved(pg, f):
    t = pgt(pg)
    f.check('Unfulfilled' in t and 'Open in shipping' in t and txt(pg, ['t-u', 't-tot']) == '%d|%s' % (N.UNITS1, money(N.TOTAL1)), 'step 4: SO-30418 Unfulfilled, 72 units, $670.80')


def pick(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Pick' and txt(pg, ['lp-0', 'lp-1']) == '60 ea|12 ea' and 'Auto pick' in t, 'step 5: the Pick tab, 60 and 12 left to pick, Auto pick')
    f.check('A-12 120, A-13 90' in t and 'D-03 40' in t and str(N.ON_HAND_BRG) in t and 'BRG-6205-2RS' in t and 'BLT-B52' in t, 'step 5: stock of the two stocked items')


def end(pg, f):
    f.check(txt(pg, ['pk-0', 'pk-1', 'pk-u', 'lp-0', 'lp-1']) == '60 ea|12 ea|%d|0 ea|0 ea' % N.UNITS1, 'step 6: 60 from A-12, 12 from D-03, 72 units, nothing left')
    t = pgt(pg)
    f.check('A-12' in t and 'D-03' in t and 'Nothing left to pick' in t, 'step 6: bins A-12 and D-03')


PLAN = [('Two numbers, one stocked item', str(N.ON_HAND_BRG)), ('Search by their number', 'Add items (2)'),
        ('The order reads in their numbers', money(N.TOTAL1)), ('Saved as an open order', 'Unfulfilled'),
        ('It picks from the item you stock', 'Auto pick'), ('Ordered by theirs, picked as yours', 'Nothing left to pick')]
f = run_all(1, PLAN, ['72', 'BRG-6205-2RS', 'BLT-B52'], drag=item_screen, extra={'before': {0: start, 2: search, 3: lines, 4: saved, 5: pick}, 'after': end}, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
