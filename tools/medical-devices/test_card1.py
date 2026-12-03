#!/usr/bin/env python3
"""Card 1 click through (both modes), numbers, layout, variety, timing, navigation and phone checks.
Run: python3 tools/medical-devices/test_card1.py. The brief's sums are asserted in numbers_check.py first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numbers_check  # noqa: F401  (asserts 200 + 300 = 500 devices, 260 + 240 = 500, available 0 after the hold)
from meddev_tests import run_all, js, testlib, readonly_start, no_typing


def txt(pg, ids):
    return js(pg, "return %r.map(function(i){var e=r.getElementById(i);return e?e.textContent:null}).join('|')" % ids)


def pgt(pg):
    return js(pg, "return r.getElementById('pg').innerText")


def start(pg, f):
    f.check(js(pg, "return r.querySelector('.fwin').getAttribute('data-scr')") == 'Receiving', 'start: the receiving screen')
    t = pgt(pg)
    f.check('No lot record yet' in t, 'start: no lot record before Receive')
    f.check(not any(x in t for x in ('250 kg', 'Aug 31, 2028', 'WO-0412', 'WO-0419', 'Lakeview', 'Available')), 'start: nothing derived from the lot before Receive')
    readonly_start(pg, f, 'PC-4471')


def received(pg, f):
    t = pgt(pg)
    f.check(txt(pg, ['l-st']) == 'Available' and '250 kg' in t and 'Aug 31, 2028' in t, 'step 1: lot PC-4471, 250 kg, expires Aug 31, 2028, available')
    d = js(pg, "var i=r.getElementById('iq2');return i?[i.value,i.readOnly,i.getAttribute('tabindex')].join('|'):null")
    f.check(d == 'PC-4471|true|-1', 'step 1: the trace field is prefilled and read only (%s)' % d)
    f.check('WO-0412' not in t, 'step 1: no builds before Search')


def builds(pg, f):
    f.check(txt(pg, ['w-0', 'w-1', 't-dev']) == '200 devices|300 devices|500 devices', 'step 2: WO-0412 200 + WO-0419 300 = 500 devices')
    f.check('Lakeview' not in pgt(pg), 'step 2: no customers before Show customers')


def customers(pg, f):
    f.check(txt(pg, ['c-0', 'c-1', 't-dev']) == '260 devices|240 devices|500 devices', 'step 3: Lakeview 260 + Summit 240 = 500 devices')


def serial(pg, f):
    f.check(txt(pg, ['p-0', 'p-1', 'p-2', 'p-3', 'p-4']) == 'MH-2210|TB-0907|CN-3315|FB-1184|LB-0562', 'step 4: housing, tubing, connector, board and label, each with its lot')
    f.check('Housing' in pgt(pg) and 'Board' in pgt(pg), 'step 4: the parts are named')


def end(pg, f):
    f.check(txt(pg, ['l-st', 'l-av', 'l-hd']) == 'On hold|0 kg|50 kg', 'step 5: status On hold, available 0 kg, 50 kg held')


PLAN = [('Receive a lot with its expiry', '250 kg'), ('Search the lot forward', 'WO-0419'),
        ('Every customer it reached', 'Summit Surgical'), ('One serial back to its parts', 'LB-0562'),
        ('Hold the lot from further use', 'On hold')]
f = run_all(1, PLAN, ['0 kg', '500 devices'], extra={'before': {0: start, 1: received, 2: builds, 3: customers, 4: serial}, 'after': end},
            drag=no_typing(1, 'PC-4471'), start=start)
print('\n%d failures' % len(f)); sys.exit(1 if f else 0)
