#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/import-export-inventory-software/test_card1.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 180 + 120 + 150 + 140 = 590 ordered, 426 received, 164 still expected, 70 percent
from iex_tests import run_all, js, testlib
from playwright.sync_api import sync_playwright


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def scr(pg):
    return js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')")


def start(pg, f):
    f.check(scr(pg) == 'Receiving', 'start: Operations, Receiving')
    t = pgt(pg)
    f.check('Purchase orders' in t and 'Receiving tickets' in t and 'Transfer orders' in t, 'start: the three Receiving sub tabs')
    for po, ven, due, st, ful in [x for x in N.LIST]:
        f.check(po in t and ven in t and due in t and ful in t, 'start: %s, %s, %s, %s' % (po, ven, due, ful))
    f.check(not any(x in t for x in ('RCV5120-1', '70%', 'Receiving In Progress', 'Receiving ticket created')), 'start: no ticket yet, PO5120 at 0 percent')
    f.check(js(pg, "return r.querySelectorAll('#pg .row:not(.h)').length") == 13, 'start: 12 purchase orders and the paging row')
    f.check(js(pg, "return r.querySelectorAll('#pg input').length") == 0, 'start: no typing field')


def ticket(pg, f):
    f.check(scr(pg) == 'Receive ticket', 'step 1: the Receive ticket page')
    t = pgt(pg)
    f.check('Receive RCV5120-1' in t and 'In progress' in t and 'PO5120' in t and 'BFC-40HC-2291' in t, 'step 1: RCV5120-1, In progress, PO5120, vendor reference number')
    f.check('Receiving ticket created' in t and 'Bulk receive' in t and 'Finish receiving' in t, 'step 1: snackbar, Bulk receive and Finish receiving')
    for h in ('Vendor SKU', 'Expected', 'Progress on PO', 'Progress', 'Actions'):
        f.check(h in t, 'step 1: column %s' % h)
    f.check(txt(pg, ['g-0', 'g-1', 'g-2', 'g-3']) == '0 ctn|0 ctn|0 ctn|0 ctn', 'step 1: nothing received yet')
    f.check(txt(pg, ['i-t']) == '0 of %d ctn received' % N.ORDERED, 'step 1: 590 cartons expected')
    f.check(all(('%s' % x[0]) in t and ('%d ctn' % x[1]) in t for x in N.PO), 'step 1: MG-12W 180, MG-12S 120, BW-6W 150, PL-10W 140 ctn')


def first(pg, f):
    f.check(scr(pg) == 'Receive ticket' and txt(pg, ['g-0', 'g-1', 'i-t']) == '180 ctn|0 ctn|180 of %d ctn received' % N.ORDERED, 'step 2: MG-12W 180 ctn received')
    f.check('Marked this item as received.' in pgt(pg), 'step 2: snackbar Marked this item as received.')


def short(pg, f):
    f.check(txt(pg, ['g-0', 'g-1', 'g-2', 'i-t']) == '180 ctn|96 ctn|0 ctn|276 of %d ctn received' % N.ORDERED, 'step 3: MG-12S 96 ctn, 180 + 96 = 276')
    f.check('96 of 120' in pgt(pg) and N.STILL[1] == 24, 'step 3: 96 of 120 on the PO, 24 still expected')


def three(pg, f):
    f.check(txt(pg, ['g-0', 'g-1', 'g-2', 'g-3', 'i-t']) == '180 ctn|96 ctn|150 ctn|0 ctn|%d of %d ctn received' % (N.RECEIVED, N.ORDERED), 'step 4: 180 + 96 + 150 = 426 of 590 ctn')
    f.check('0 of 140' in pgt(pg), 'step 4: PL-10W still 0 of 140')


def done(pg, f):
    t = pgt(pg)
    f.check(scr(pg) == 'Receive ticket' and 'Completed' in t and 'Receiving finished' in t, 'step 5: RCV5120-1 is Completed, snackbar Receiving finished')
    f.check(txt(pg, ['i-o']) == str(sum(N.STILL)) and 'PO5120 stays open' in t, 'step 5: PO5120 stays open, 164 ctn still expected')


def end(pg, f):
    f.check(scr(pg) == 'Receiving' and txt(pg, ['r-p']) == '%d%%' % N.RECEIVED_PCT, 'step 6: PO5120 Received % is 70%')
    t = pgt(pg)
    f.check('RCV5120-1' in t and 'Receiving In Progress' in t and 'Open' in t, 'step 6: RCV5120-1 link, PO status Open, Receiving In Progress')
    f.check(t.count('Receiving In Progress') == 1 and t.count('RCV5120-1') == 1, 'step 6: the other rows are unchanged')


def dialogs(f):
    """The Receive Items dialog and the Finish receiving dialog show briefly before they save. Read them 400 ms after the click."""
    with sync_playwright() as p:
        b = testlib.browser(p)
        pg, errs = testlib.open_card(b, 1, 1300, 604)
        pg.locator('#cv').scroll_into_view_if_needed()
        pg.locator('#cv .mtg [data-m="try"]').click()
        want = [None, ('Receive Items', ['180', 'BF-2609', 'R-02-1', 'Expected 180 ctn', 'Save & Print']), ('Receive Items', ['96', 'BF-2610', 'R-02-2', 'Expected 120 ctn']),
                ('Receive Items', ['150', 'BF-2611', 'R-04-1', 'Expected 150 ctn']), ('Finish receiving', ['Finish this ticket', 'The purchase order stays open', 'Close the purchase order', 'MG-12S 96 of 120']), None]
        for i in range(6):
            pg.wait_for_timeout(1700)
            pg.locator('#cv .hint').first.click()
            pg.wait_for_timeout(400)
            if want[i]:
                t = pgt(pg)
                f.check(scr(pg) == want[i][0] and all(x in t for x in want[i][1]), 'dialog %d: %s shows %s' % (i + 1, want[i][0], ', '.join(want[i][1])))
        f.check(not errs, 'dialogs: no page errors')
        pg.close(); b.close()


PLAN = [('One container, one purchase order', 'RCV5120-1'), ('A lot and a bin for every line', '180 ctn'),
        ('Short by 24, and it stays expected', '96 of 120'), ('Three lines in, one still on the next boat', 'BW-6W'),
        ('Finish the ticket, keep the PO open', 'Completed'), ('70 percent in, the rest still open', '70%')]
f = run_all(1, PLAN, ['70%', 'RCV5120-1'], extra={'before': {0: start, 1: ticket, 2: first, 3: short, 4: three, 5: done}, 'after': end}, drag=dialogs, start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
