#!/usr/bin/env python3
"""Card 4 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/wholesale-inventory-software/test_card4.py. The sums are asserted in numbers_check.py first, and the
expected screen text below is formatted from the same values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check as N  # asserts 1,107 + 492 + 432 + 364 = 2,395, 372 + 291 + 234 + 210 = 1,107, 2,395 - 117 = 2,278
from wis_tests import run_all, js, readonly_start, no_typing


def money(x):
    return ('-' if x < 0 else '') + '${:,.2f}'.format(abs(x))


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.querySelector('.fwin .mn').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Commissions', 'start: the rep commissions screen')
    t = pgt(pg)
    f.check('Built in Studio' in t, 'start: the screen says it is built in Studio')
    f.check(not any(x in t for x in (money(N.EARNED), money(N.SALES), 'SO-10461')), 'start: no figures before Show Commissions')
    readonly_start(pg, f, 'R. Delgado, Nov 2026')


def lines(pg, f):
    f.check(txt(pg, ['c-s', 'c-e']) == '%s|%s' % (money(N.SALES), money(N.EARNED)), 'step 1: $44,590.00 shipped, $2,395.00 earned')
    f.check(txt(pg, ['pl-0', 'pl-1', 'pl-2', 'pl-3']) == '|'.join(money(c) for c in N.COMM), 'step 1: 1,107 + 492 + 432 + 364 by product line')


def jan(pg, f):
    f.check(txt(pg, ['jl-0', 'jl-1', 'jl-2', 'jl-3', 'j-t']) == '|'.join(money(x[1] * N.LINES[0][2]) for x in N.JAN) + '|' + money(N.COMM[0]), 'step 2: 372 + 291 + 234 + 210 = $1,107.00')


def balance(pg, f):
    f.check(txt(pg, ['bl-b']) == money(N.BAL), 'step 3: 640.00 - 640.00 + 2,395.00 = $2,395.00 balance')


def adj(pg, f):
    f.check(txt(pg, ['ad-a', 'ad-b']) == '%s|%s' % (money(N.ADJ), money(N.BAL + N.ADJ)), 'step 4: adjustment -$117.00, balance after $2,278.00')
    f.check('Draft' in pgt(pg), 'step 4: the adjustment is a draft until posted')


def end(pg, f):
    f.check(txt(pg, ['bl-b', 'bl-b2']) == '%s|%s' % (money(N.BAL + N.ADJ), money(N.BAL + N.ADJ)), 'step 5: balance $2,278.00')
    f.check('Recorded' in pgt(pg), 'step 5: the adjustment is Recorded')


PLAN = [('Commission by product line', money(N.EARNED)), ('Every line that earned it', money(N.COMM[0])),
        ('A running balance per rep', money(N.BAL)), ('Reviewed before it posts', money(N.ADJ)),
        ('The balance updates', money(N.BAL + N.ADJ))]
f = run_all(4, PLAN, [money(N.BAL + N.ADJ), 'Recorded'], extra={'before': {0: start, 1: lines, 2: jan, 3: balance, 4: adj}, 'after': end},
            drag=no_typing(4, 'R. Delgado, Nov 2026'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
