#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/cold-storage-inventory-management-software/test_card3.py. The sums are asserted in numbers_check.py
first, and the expected screen text below is formatted from the same values."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 56 + 56 + 40 = 152, 152 + 36 = 188, 188 - 36 = 152
from cs_tests import run_all, js, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def nohint(pg, f, label):
    """The card shows the hold as a status only: no wording that says a held lot cannot be picked or shipped."""
    t = pgt(pg).lower()
    f.check(not re.search(r'pick|ship|order|block|cannot|can.t|unavailable|available', t), '%s: nothing says the hold stops a pick or an order' % label)


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Lots', 'start: Lots, lot field')
    t = pgt(pg)
    f.check(not any(l[0] in t for l in N.HOLD) and str(N.HOLD_CS) not in t, 'start: nothing from lot OP-1108 before Search')
    readonly_start(pg, f, 'OP-1108')


def found(pg, f):
    f.check(txt(pg, ['q-0', 'q-1', 'q-2', 'lt', 'oh', 'ls']) == '%s|%d|%d|Received' % ('|'.join(str(h[2]) for h in N.HOLD), N.HOLD_CS, N.HOLD_CS), 'step 1: 56 + 56 + 40 = 152 cs, Received')
    nohint(pg, f, 'step 1')


def review(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['rq']) == '3' and 'no change' in t and t.count('Quarantined') >= 3, 'step 2: 3 labels to Quarantined, quantity no change')
    nohint(pg, f, 'step 2')


def held(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['oh', 'ls', 'lt']) == '%d|Quarantined|%d' % (N.HOLD_CS, N.HOLD_CS) and t.count('Quarantined') >= 5, 'step 3: lot and 3 labels Quarantined, 152 cs on hand')
    nohint(pg, f, 'step 3')


def listed(pg, f):
    f.check(txt(pg, ['q-n', 'q-c', 'q-t']) == '2|%d|%d' % (N.HOLD_CS + N.OTHER[2], N.HOLD_CS + N.OTHER[2]), 'step 4: 2 lots, 152 + 36 = 188 cs')
    nohint(pg, f, 'step 4')


def end(pg, f):
    f.check(txt(pg, ['q-n', 'q-c', 'q-r']) == '1|%d|1' % N.HOLD_CS, 'step 5: CV-1117 released, 1 lot, 152 cs on hold')
    t = pgt(pg)
    f.check(t.count('Released from Quarantined') >= 1 and 'CV-1117' in t, 'step 5: the release is in the history')
    f.check(not js(pg, "return [].some.call(r.querySelectorAll('.fwin .mn .row,.fwin .mn .vr'),function(e){return e.textContent.indexOf('CV-1117')>-1&&/Received/.test(e.textContent)})"), 'step 5: no status word is shown for the released lot')
    nohint(pg, f, 'step 5')


PLAN = [('One lot in three bins, 152 cases', '152'), ('Review the hold before it applies', 'Quarantine (3)'),
        ('The whole lot is on hold', 'Quarantined'), ('Every held lot in one list', '188'),
        ('Released when it checks out', 'CV-1117')]
f = run_all(3, PLAN, ['152', 'OP-1108'], extra={'before': {0: start, 1: found, 2: review, 3: held, 4: listed}, 'after': end},
            drag=no_typing(3, 'OP-1108'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
