"""Lumber and building material distributors test setup (copied from tools/wholesale-inventory-software/wis_tests.py,
itself from tools/chemicals/chem_tests.py).

Points the shared harness (tools/electronics/testlib.py) at graphics/lumber-inventory-software, adds the banned
words for this page, and keeps the checks from the chemicals build:
  * layout: under 520 px of card width the card is a phone stage, so the window sits inside the card;
  * variety: each card's storyboard (card N's STORY) passes the rules in variety_check.py;
  * phone band: at card widths 340, 358, 390 and 480 the last block of every phone screen reaches the bottom of the
    window (gap at most 24 px) and nothing is clipped;
  * navigation walk at 1300, 768, 480, 390 and 340 px: after every step the screen, breadcrumb and active nav item match
    the storyboard, and on the phone every target sits inside the window, captions are one line and nothing overflows.
"""
import importlib, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'electronics'))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(os.path.dirname(HERE), 'footwear'))
import testlib  # noqa: E402
import variety_check  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

testlib.KEY = 'lumber-inventory-software'
testlib.SHOTS = os.environ.get('GFX_SHOTS', '/tmp/lumber_shots')
os.makedirs(testlib.SHOTS, exist_ok=True)
# house rules: no dashes as punctuation (testlib), Sutton not Digit, BOM never recipe, no plan, tier or pricing wording,
# no market size words, no concept, live demo or illustrative tags, none of the capabilities held back for this page
# (board foot or linear foot units and unit conversion, cut to length, offcuts, remnants, yield, grade or species
# fields, per job prices, offline use, point of sale, integrations), and no real lumber, mill, dealer, supplier,
# hardware brand or software vendor names
testlib.EXTRA_CLAIMS = re.compile(
    r'(?i:\bsmall\b|mid ?size|enterprise edition|\blarge\b|startup|concept|live demo|live product demo|illustrative|\bplan\b|\bplans\b|\btier\b|pricing|upgrade|subscription|'
    r'compliance|compliant|certified|guarantee|recipe|board ?f(oo|ee)t|\bbd\.? ?ft\b|\bmbf\b|\bbf\b|linear f(oo|ee)t|\blf\b|unit conversion|convert(s|ed)? (from |to )?(board|feet|pieces)|'
    r'cut to length|offcut|off.cut|remnant|\byield|\bgrade|species|\bspf\b|\bkiln|\bkd\b|douglas|\bfir\b|\bpine\b|\bcedar|\boak\b|hem.fir|treated|attribute|'
    r'per job|job pric|project pric|offline|point of sale|quickbooks|xero|shopify|integration|'
    r'\beci\b|dmsi|agility|epicor|lumbertrack|woodpro|acumatica|netsuite|katana|mrpeasy|fishbowl|cin7|inflow|\bsage\b|\bsap\b|odoo|'
    r'home depot|lowe.?s|menards|84 lumber|builders firstsource|bluelinx|boise|weyerhaeuser|georgia.?pacific|louisiana.?pacific|\blp\b|canfor|west fraser|interfor|'
    r'sierra pacific|hampton|roseburg|probuild|us ?lbm|carter lumber|\bace\b|true value|do it best|orgill|simpson|strong.?tie|grip.?rite|fastenal|grainger)'
    r'|Digit|\bPOS\b')
js, pill = testlib.js, testlib.pill
_orig_layout = testlib.layout_checks


def layout_checks(f, pg, n, label):
    if not js(pg, "return r.querySelector('.shot').classList.contains('ph')"):
        return _orig_layout(f, pg, n, label)
    d = js(pg, '''var cv=document.getElementById('cv').getBoundingClientRect(),w=r.querySelector('.fwin').getBoundingClientRect(),p=r.getElementById('pg');
return {in_:w.left>=cv.left&&w.right<=cv.right+0.5&&w.bottom<=cv.bottom,ratio:cv.height/cv.width,cw:cv.width,ov:p.scrollWidth-p.clientWidth,gap:cv.bottom-w.bottom,bn:getComputedStyle(r.querySelector('.bn')).display,rail:getComputedStyle(r.querySelector('.rail')).display,tap:[].map.call(r.querySelectorAll('.studio-chip,.mtg button,.tbar .rp'),function(b){return Math.round(b.getBoundingClientRect().height)})};''')
    want = 1.0 if d['cw'] <= 400 else 1 - 0.12 * (d['cw'] - 400) / 120
    f.check(d['in_'], '%s phone: the window sits inside the card' % label)
    f.check(abs(d['ratio'] - want) < 0.02, '%s phone: stage height %.2f of its width (want %.2f)' % (label, d['ratio'], want))
    f.check(d['ov'] <= 0, '%s phone: nothing overflows sideways' % label)
    f.check(d['gap'] < 16, '%s phone: only a slim strip of photo under the window (%.0f px)' % (label, d['gap']))
    f.check(min(d['tap']) >= 39, '%s phone: controls are 40 px tap targets %s' % (label, d['tap']))
    f.check(d['bn'] == 'none' and d['rail'] == 'none', '%s phone: no side nav and no bottom bar' % label)


testlib.layout_checks = layout_checks


# card 3 shows the purchase unit (board feet, bf) on purchasing screens, so it lifts the board foot bans and bans the
# sales side instead: no selling, quoting or pricing in board feet, no conversion on sales lines
BF_WORDS = r'board ?f(oo|ee)t|\bbd\.? ?ft\b|\bmbf\b|\bbf\b|'
assert BF_WORDS in testlib.EXTRA_CLAIMS.pattern
CARD3_CLAIMS = re.compile(testlib.EXTRA_CLAIMS.pattern.replace(BF_WORDS, r'\bmbf\b|sell(s|ing)? (in|by)|sold (in|by)|sales (line|order|uom|unit)|customer price|quote|invoice in pcs|') )



def variety(n, f):
    m = importlib.import_module('card%d' % n)
    head = ['#', 'screen', 'target type', 'position']
    rows = [[str(i + 1), s, t, p] for i, (s, _, t, p) in enumerate(m.STORY)]
    probs = variety_check.check('card %d' % n, head, rows)
    f.check(not probs, 'variety: %d steps, %d screens, %d target types, %d positions %s' % (
        len(rows), len({r[1] for r in rows}), len({r[2] for r in rows}), len({r[3] for r in rows}), probs or ''))
    f.check(len(m.STORY) == m.STEPS, 'variety: the storyboard has one row per step')
    return m.STORY


def state(pg):
    return js(pg, "var w=r.querySelector('.fwin'),a=r.querySelector('.ni.on,.bi.on');return {scr:w.getAttribute('data-scr'),mod:w.getAttribute('data-mod'),bc:r.getElementById('bc').textContent,nav:a&&a.getAttribute('data-m')}")


BAND_JS = """var p=r.getElementById('pg'),last=null;[].forEach.call(p.children,function(c){if(c.offsetHeight&&getComputedStyle(c).display!=='none')last=c;});
var bot=last?last.offsetTop+last.offsetHeight-p.offsetTop:0,lim=p.clientHeight-parseFloat(getComputedStyle(p).paddingBottom);
var clip=[].some.call(p.querySelectorAll('.row,.vr,.tile,.cd,.act,.fb,.seg,.cbn,.lnk'),function(e){if(!e.offsetHeight||e.closest('[style*="display: none"]'))return false;var b=e.offsetTop+e.offsetHeight-p.offsetTop;return e.offsetParent===p.offsetParent&&b>lim+1;});
return {gap:lim-bot,clip:clip||bot>lim+1};"""


def band(pg, f, label):
    """Phone rule: no empty band. The last block on the phone screen reaches the bottom of the window (gap at most
    24 design px) and nothing is clipped."""
    d = js(pg, BAND_JS)
    f.check(d['gap'] <= 24 and not d['clip'], '%s: the screen fills the phone window (gap %.0f px%s)' % (label, d['gap'], ', clipped' if d['clip'] else ''))


def nav_walk(n, story, f, vw, cw, label, extra=None):
    """Try it through every step, checking screen, breadcrumb and nav after each, and the phone rules when narrow."""
    with sync_playwright() as p:
        b = testlib.browser(p)
        pg, errs = testlib.open_card(b, n, vw, cw)
        pg.locator('#cv').scroll_into_view_if_needed()
        pg.locator('#cv .mtg [data-m="try"]').click()
        phone = js(pg, "return r.querySelector('.shot').classList.contains('ph')")
        prev = state(pg)
        seen = {prev['scr']}
        if phone:
            pg.wait_for_timeout(600)
            band(pg, f, '%s start' % label)
        for i, (scr, mod, typ, pos) in enumerate(story):
            pg.wait_for_timeout(1600)
            if phone:
                t = js(pg, '''var cv=document.getElementById('cv').getBoundingClientRect(),w=r.querySelector('.fwin').getBoundingClientRect(),h=r.querySelector('.hint');if(!h)return null;var b=h.getBoundingClientRect();
return b.width>0&&b.left>=cv.left-1&&b.right<=cv.right+1&&b.top>=Math.max(cv.top,w.top)-1&&b.bottom<=Math.min(cv.bottom,w.bottom)+1;''')
                f.check(t, '%s step %d: the target is inside the phone window' % (label, i + 1))
            if extra and i in extra:
                extra[i](pg, f)
            pg.locator('#cv .hint').first.click()
            pg.wait_for_timeout(700)
            st = state(pg)
            seen.add(st['scr'])
            f.check(scr in (prev['scr'], st['scr']), '%s step %d: on screen "%s" (%s to %s)' % (label, i + 1, scr, prev['scr'], st['scr']))
            f.check(mod in (prev['mod'], st['mod']) and st['nav'] == st['mod'], '%s step %d: module %s, active nav item follows (%s)' % (label, i + 1, mod, st['nav']))
            if typ in ('nav item', 'breadcrumb'):
                f.check(st['mod'] != prev['mod'] and st['bc'] != prev['bc'] and st['scr'] != prev['scr'], '%s step %d: navigation changes the screen, breadcrumb and nav' % (label, i + 1))
            elif st['scr'] != prev['scr'] and not phone:
                f.check(st['bc'] != prev['bc'], '%s step %d: a new screen moves the breadcrumb' % (label, i + 1))
            if phone:
                c = js(pg, '''var c=r.querySelector('.cap:not(.turn)'),m=c.querySelector('.m'),cv=document.getElementById('cv').getBoundingClientRect(),b=c.getBoundingClientRect(),p=r.getElementById('pg');
return {one:m.scrollHeight<=m.clientHeight+1&&m.getBoundingClientRect().height<30,sub:!!c.querySelector('.s')&&getComputedStyle(c.querySelector('.s')).display!=='none',full:m.scrollWidth<=m.clientWidth+1,in_:b.left>=cv.left-1&&b.right<=cv.right+1&&b.bottom<=cv.bottom+1,ov:p.scrollWidth-p.clientWidth,vo:Math.max(p.scrollHeight-p.clientHeight,[].reduce.call(p.querySelectorAll('.cd,.doc,.prc,.wbox'),function(m,e){return Math.max(m,e.scrollHeight-e.clientHeight);},0))}''')
                f.check(c['one'] and not c['sub'], '%s step %d: caption is one line with no subtext' % (label, i + 1))
                f.check(c['full'], '%s step %d: the caption fits without being cut' % (label, i + 1))
                f.check(c['in_'], '%s step %d: caption inside the card' % (label, i + 1))
                f.check(c['ov'] <= 0, '%s step %d: nothing overflows sideways' % (label, i + 1))
                f.check(c['vo'] <= 1, '%s step %d: nothing cut off at the bottom (%dpx over)' % (label, i + 1, c['vo']))
                band(pg, f, '%s step %d' % (label, i + 1))
            testlib.shot(pg, 'card%d_%s_%d.png' % (n, label.replace(' ', ''), i + 1))
            prev = st
        f.check({x[0] for x in story} <= seen, '%s: visits every storyboard screen' % label)
        f.check('Done' in pill(pg), '%s: reaches Done' % label)
        f.check(not errs, '%s: no page errors %s' % (label, errs[:2]))
        pg.close()
        b.close()


def timing(n, f, start=None):
    """The walkthrough starts within 1.5 s of the card coming into view and the first result is up by 4 s.
    start(pg, f) checks the start screen (nothing that depends on the input before it is typed or picked)."""
    with sync_playwright() as p:
        b = testlib.browser(p)
        pg, errs = testlib.open_card(b, n, 1300, 604)
        if start:
            start(pg, f)
        t0 = pg.evaluate('performance.now()')
        pg.locator('#cv').scroll_into_view_if_needed()
        pg.wait_for_function("()=>{const h=document.querySelector('#cv [data-sxg-host]');return h.shadowRoot.querySelector('.fw-ghost.on')}", timeout=5000)
        t1 = pg.evaluate('performance.now()') - t0
        f.check(t1 < 1500, 'timing: the walkthrough starts %.0f ms after the card comes into view (under 1,500)' % t1)
        pg.wait_for_function("()=>{const h=document.querySelector('#cv [data-sxg-host]');return h.shadowRoot.querySelector('.cap.on')}", timeout=8000)
        t2 = pg.evaluate('performance.now()') - t0
        f.check(t2 < 4000, 'timing: the first result and caption are up %.0f ms after the card comes into view (under 4,000)' % t2)
        f.check(not errs, 'timing: no page errors %s' % errs[:2])
        pg.close()
        b.close()


def readonly_start(pg, f, value):
    """The demo input rules: the one input is prefilled, read only, out of the tab order, gray and ignores the pointer,
    and a button sits beside it."""
    d = js(pg, """var i=r.querySelector('.fb input'),b=r.querySelector('.fb button'),cs=getComputedStyle(i);
return {n:r.querySelectorAll('#pg input').length,v:i.value,ro:i.readOnly,ti:i.getAttribute('tabindex'),pe:cs.pointerEvents,bg:cs.backgroundColor,btn:!!b&&i.closest('.fb').contains(b)}""")
    f.check(d['n'] == 1 and d['v'] == value, 'start: the field is prefilled with %s (%s)' % (value, d['v']))
    f.check(d['ro'] and d['ti'] == '-1' and d['pe'] == 'none', 'start: the field is read only, tabindex -1, no pointer events')
    f.check(d['bg'] == 'rgb(244, 244, 245)', 'start: the field is gray (%s)' % d['bg'])
    f.check(d['btn'], 'start: the button sits beside the field')
    f.check(js(pg, "return r.querySelectorAll('.em,.smp,.sc').length") == 0, 'start: no sample buttons and no error lines')


def no_typing(n, value):
    """Watch never types: the field holds its value from the first frame, and the ghost cursor goes straight to the
    button beside it. In Try it, typing into the field changes nothing."""
    def chk(f):
        with sync_playwright() as p:
            b = testlib.browser(p)
            pg, errs = testlib.open_card(b, n, 1300, 604)
            pg.locator('#cv').scroll_into_view_if_needed()
            vals = set()
            for _ in range(14):
                v = js(pg, "var i=r.querySelector('.fb input');return i?i.value:null")
                if v is not None:
                    vals.add(v)
                pg.wait_for_timeout(150)
            f.check(vals == {value}, 'watch: no typing animation, the field holds %s throughout (%s)' % (value, sorted(vals)))
            pg.close()
            pg, errs = testlib.open_card(b, n, 1300, 604)
            pg.locator('#cv').scroll_into_view_if_needed()
            pg.locator('#cv .mtg [data-m="try"]').click(); pg.wait_for_timeout(400)
            pg.keyboard.press('Tab'); pg.keyboard.type('9')
            f.check(js(pg, "return r.querySelector('.fb input').value") == value, 'try: the field cannot be typed into')
            f.check(not errs, 'no typing check: no page errors')
            pg.close()
            b.close()
    return chk


def run_all(n, plan, numbers, extra=None, drag=None, start=None):
    f = testlib.run_card(n, plan, numbers, extra=extra)
    story = variety(n, f)
    timing(n, f, start)
    nav_walk(n, story, f, 1300, 604, 'desktop')
    nav_walk(n, story, f, 768, 604, 'tablet 768')
    nav_walk(n, story, f, 390, 358, 'phone 390')
    nav_walk(n, story, f, 1024, 480, 'phone 480')
    nav_walk(n, story, f, 372, 340, 'phone 340')
    nav_walk(n, story, f, 422, 390, 'phone 390 card')
    if drag:
        drag(f)
    return f
