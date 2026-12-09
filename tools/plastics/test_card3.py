#!/usr/bin/env python3
"""Card 3 click through (both modes), numbers, layout and text checks. Run: python3 tools/plastics/test_card3.py
Press & Mold Scheduling. Hours to 0.1, percent whole (half up), compound to 0.1 lb. A press day is 24 hours, the board starts Monday 00:00."""
import os, sys
from decimal import Decimal as D
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plastics_tests import run_card, js

# run hours at the planned rate
assert D(36000) / 1500 == 24 and D(24000) / 1000 == 24 and D(30000) / 2000 == 15 and D(40000) / 2000 == 20 and D(30000) / 1500 == 20
# the new run behind RUN-7718 on Press 4 starts Tue 00:00 (24 h) and ends Tue 20:00 (44 h). RUN-7719 holds M-0412 from 24 h to 39 h. Overlap 15 h.
assert 24 + 20 == 44 and min(44, 39) - max(24, 24) == 15
# after Move up: RUN-7720 0 to 20 h, RUN-7718 20 to 44 h (Tue 20:00). RUN-7720 ends before RUN-7719 starts at 24 h
assert 0 + 20 == 20 and 20 + 24 == 44 and 20 <= 24
# compound for the run and press load over 72 h
assert D(40000) * D('0.0275') == D('1100.0')
assert 24 + 15 == 39 and 20 + 24 == 44 and 39 + 44 + 20 == 103
assert round(D(39) / 72 * 100) == 54 and round(D(44) / 72 * 100) == 61 and round(D(20) / 72 * 100) == 28 and round(D(103) / 216 * 100) == 48


def txt(pg, i):
    return js(pg, "var e=r.getElementById('%s');return e?e.textContent.trim():null" % i)


def start(pg, f):
    f.check(js(pg, "return r.getElementById('ic').value") == '40,000', 'start: caps prefilled with 40,000')
    f.check(js(pg, "return [].map.call(r.querySelectorAll('#rf input:disabled'),function(e){return e.value}).join('|')") == 'RUN-7720|CAP-38|Press 4|M-0412|2,000', 'start: run, item, press, mold and rate prefilled and locked')
    f.check(not js(pg, "return !!r.getElementById('hr7720')"), 'start: RUN-7720 is not on the board yet')
    f.check(not js(pg, "return !!r.getElementById('ov')") and not js(pg, "return !!r.getElementById('mv')"), 'start: no overlap shown and no Move up before the run is added')
    f.check(js(pg, "return !!r.getElementById('load')") and not js(pg, "return !!r.getElementById('lt')"), 'start: press load empty until its step')
    f.check([txt(pg, 't3'), txt(pg, 't4'), txt(pg, 't6')] == ['39.0 h', '24.0 h', '20.0 h'], 'start: subtotals 39.0, 24.0 and 20.0 h')
    js(pg, "var e=r.getElementById('ic');e.value='lots';e.dispatchEvent(new Event('input',{bubbles:true}))")
    pg.locator('#cv .hint').first.click(); pg.wait_for_timeout(400)
    f.check(js(pg, "return r.getElementById('fc').classList.contains('err')"), 'step 1: a bad cap count shows an inline error')
    js(pg, "var e=r.getElementById('ic');e.value='40,000';e.dispatchEvent(new Event('input',{bubbles:true}))")


def added(pg, f):
    f.check((txt(pg, 'hr7720'), txt(pg, 'sr7720')) == ('20.0', 'Tue 00:00'), 'step 1: RUN-7720 is 20.0 h and starts Tue 00:00')
    f.check(txt(pg, 'ov').startswith('Overlap 15.0 h'), 'step 1: mold overlap is 15.0 h')
    f.check(txt(pg, 't4') == '44.0 h', 'step 1: Press 4 holds 44.0 h')
    f.check(js(pg, "return !!r.getElementById('mv')"), 'step 1: Move up is offered')
    f.check(not js(pg, "return !!r.getElementById('lt')"), 'step 1: press load still empty')


def moved(pg, f):
    f.check((txt(pg, 'sr7720'), txt(pg, 'sr7718')) == ('Mon 00:00', 'Mon 20:00'), 'step 2: RUN-7720 starts Mon 00:00 and RUN-7718 Mon 20:00')
    f.check(not js(pg, "return !!r.getElementById('ov')") and js(pg, "return !!r.getElementById('clr')"), 'step 2: the overlap is gone')
    f.check(not js(pg, "return !!r.getElementById('rsv')"), 'step 2: nothing reserved yet')


def reserved(pg, f):
    f.check('1,100.0 lb' in txt(pg, 'rsv'), 'step 3: 1,100.0 lb reserved')


def released(pg, f):
    f.check('released to Press 4' in js(pg, "return r.getElementById('hst').textContent"), 'step 4: header shows the run released to Press 4')
    f.check(not js(pg, "return !!r.getElementById('lt')"), 'step 4: press load still empty before its step')


def end(pg, f):
    got = [txt(pg, k) for k in ('l3', 'p3', 'l4', 'p4', 'l6', 'p6', 'lt', 'pt')]
    f.check(got == ['39.0 h', '54%', '44.0 h', '61%', '20.0 h', '28%', '103.0 h', '48%'], 'step 5: press load 39.0 h 54 pct, 44.0 h 61 pct, 20.0 h 28 pct, 103.0 h 48 pct (%s)' % got)


PLAN = [('A new run lands on a press schedule', 'overlapping 15.0 h'),
        ('Put the run first on the press', 'Mon 00:00 to 20:00'),
        ('Reserve the material before the run starts', '1,100.0 lb'),
        ('Release sends the run to its press', 'Released to Press 4'),
        ('See how full every press is', '103.0 h in all')]

f = run_card(3, PLAN, ['103.0 h', 'Mon 00:00 to 20:00', '1,100.0 lb of BLK-PP-92 reserved'], extra={'before': {0: start, 1: added, 2: moved, 3: reserved, 4: released}, 'after': end})
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
