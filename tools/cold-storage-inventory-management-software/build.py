#!/usr/bin/env python3
"""Build graphics/cold-storage-inventory-management-software/card-1.js to card-4.js from card1.py to card4.py.

Copied from tools/wholesale-inventory-software/build.py (itself from tools/chemicals). Uses the shared Watch and Try it frame in tools/electronics/frame.py (the
Brewery scaffold at 716 by 640, Studio badge and popover, Replay, ghost cursor, captions, ripple hotspots, visibility
observer, aria live region) with the app shell (SHELL) and the phone layout (PHONE). The shared frame is never edited;
on top of it, for cold storage warehouses:
  * cold storage warehouse modules in the shell (hidden, so the window shows only the app screen with its breadcrumb and header);
  * the Studio popover's "Get help" row says "From the Sutton team" (no plan wording);
  * no step arrows and no status pill at any width; the Watch and Try it toggle, Replay, the ghost cursor, the ripple
    and the prompts inside the window stay;
  * on the phone stage a 10 px strip of photo under the window, 40 px top bar controls, an icon only Studio chip
    under 430 px, and a short detail list (xw()) so no phone screen has an empty band;
  * the read only field (fb()): every card starts from one prefilled, read only input and the button beside it;
  * common.py holds the CSS and helpers all four cards share (tiles, record tables, key value lines, action bars,
    segmented control);
  * prune() drops scaffold and common CSS rules a card never uses.
Before writing anything, every number in the brief is asserted in numbers_check.py.
Run from anywhere: python3 tools/cold-storage-inventory-management-software/build.py [card numbers]"""
import importlib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(os.path.dirname(HERE), 'electronics'))
import frame  # noqa: E402
import numbers_check  # noqa: E402,F401  (asserts the brief's sums on import)
import common  # noqa: E402

frame.KEY = 'cold-storage-inventory-management-software'
frame.LABEL = 'Cold storage warehouses'
COMPANY, SUB = 'Pellow Creek Cold Storage', 'Frozen food storage and distribution'
GET_HELP = 'From the Sutton team'

# the app shell's modules for a cold storage warehouse (id, label, icon). The side nav and the bottom bar are hidden at every
# width (no module nav), so they carry no icon paths; they stay in the markup because setNav() marks the active module.
frame.MODS = [('pur', 'Purchasing', ''), ('inv', 'Inventory', ''), ('sal', 'Sales', ''), ('shp', 'Shipping', ''),
              ('rep', 'Reports', ''), ('set', 'Settings', '')]

# no step arrows and no status pill at any width (November 24, 2026); the phone stage keeps a 10 px strip of photo
# under the window and 40 px top bar controls
PHONE_STRIP_OLD = 'wh=Math.round((H-48-36)/s)'
PHONE_STRIP_NEW = 'wh=Math.round((H-48-10)/s)'
PHONE_CSS = (
 '.stp,.tbar .mode{display:none!important}'
 # no module nav (November 24, 2026): the side nav on desktop and the bottom bar on the phone stage are hidden, so the
 # window shows only the app screen with its breadcrumb and header
 '.rail,.bn,.shot.ph .bn{display:none!important}.app,.shot.ph .app{grid-template-columns:1fr}'
 '.shot.ph .studio{top:4px;left:8px}.shot.ph .studio-chip{height:40px}.shot.ph .tbar{top:4px}.shot.ph .mtg{height:40px}.shot.ph .mtg button{min-width:44px}'
 '.shot.ph .mode{height:40px}.shot.ph .tbar .rp{height:40px;min-width:40px;justify-content:center}'
 '.xw{display:none}.shot.ph .xw{display:block}.xw .row{grid-template-columns:1fr auto;font-size:10px;min-height:22px}.xw .row span:last-child{font-family:"JetBrains Mono",ui-monospace,monospace}'
 '.shot.ph .fwin:has(>.cap.on:not(.turn)) .phd>.pt,.shot.ph .fwin:has(>.cap.on:not(.turn)) .phd>.ch{opacity:0}.phd>.pt,.phd>.ch{transition:opacity .2s}'
 '.shot.ph .bi{width:44px;height:40px}.shot.ph .mtg{height:auto;padding:0;gap:0}.shot.ph .mtg button{height:40px}'
 '.shot.ph.nar .studio-chip{padding:0 10px}.shot.ph.nar .studio-chip>span:nth-child(2){position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}'
)

# the read only input every card starts from (demo input rules): prefilled, readonly, tabindex -1, gray, no pointer
# events, and the one button beside it that the reader clicks. An optional context line under it names the value and
# never shows a derived number.
FIELD_CSS = (
 '.fb{display:flex;align-items:flex-end;gap:8px;flex-wrap:nowrap}.fb .fbl{display:flex;flex-direction:column;gap:3px;min-width:0}.fb .fbl>small{font-size:8.9px;color:#71717A;white-space:nowrap}'
 '.fb .iw{position:relative;display:flex;align-items:center}.fb input{font:inherit;font-family:var(--mn);font-size:11px;height:32px;padding:0 30px 0 10px;border:1px solid #E4E4E7;border-radius:7px;background:#F4F4F5;color:#52525B;width:118px;pointer-events:none;outline:0}'
 '.fb input.w{width:150px;padding-right:10px}.fb .u{position:absolute;right:9px;font-size:9.6px;color:#A1A1AA;pointer-events:none}'
 '.fb .go{height:32px;padding:0 13px;font-size:10.4px;font-weight:600}.fb .go.done{background:#DCFCE7;border-color:#BBF7D0;color:#166534}'
 '.fb .ctx{font-size:9.6px;color:#71717A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;align-self:center;padding-top:14px;min-width:0}'
 '.shot.ph .fb{flex-wrap:wrap;row-gap:4px}.shot.ph .fb input{height:40px;font-size:11.5px;width:112px}.shot.ph .fb input.w{width:128px}.shot.ph .fb .go{height:40px;flex:1;font-size:11px}.shot.ph .fb .ctx{padding-top:0;width:100%;order:3;font-size:9.8px}'
)
FB_JS = ("function fb(o){return '<div class=\"fb\"><label class=\"fbl\"><small>'+o.lab+'</small><span class=\"iw\"><input id=\"'+o.id+'\" value=\"'+o.v+'\" aria-label=\"'+o.lab+'\" class=\"'+(o.u?'':'w')+'\" readonly tabindex=\"-1\">'+(o.u?'<span class=\"u\">'+o.u+'</span>':'')+'</span></label>'"
         "+'<button type=\"button\" class=\"bt pri go'+(o.done?' done':'')+'\" id=\"'+o.b+'\">'+(o.done||o.bt)+'</button>'+(o.ctx?'<span class=\"ctx\">'+o.ctx+'</span>':'')+'</div>';}\n")

# a short detail list each card appends to its phone screens, so they have no empty band. A card may hold more real
# facts per screen in WO[k]; fitx() (common.py) then shows as many rows as the phone window has room for, so the
# content reaches the bottom of the window at every phone width without being cut off.
XW_JS = "function xw(rows){if(typeof WO!=='undefined'&&WO[S.k])rows=rows.concat(WO[S.k]);return '<div class=\"xw\"><div class=\"cd\">'+rows.map(function(r){return '<div class=\"row\"><span>'+r[0]+'</span><span>'+r[1]+'</span></div>';}).join('')+'</div></div>';}\n"


NAV_ONLY = {'ni', 'bi', 'co', 'lg'}


def prune(n):
    """Drop rules of the shared scaffold, frame and common CSS whose classes this card never uses (each class is searched as a
    whole word in its markup and script, so anything named anywhere is kept). Only this card's file changes; the shared frame
    does not. Keeps each card under the 65 KB target."""
    from gfx_scaffold import Scaffold, COMMON_CSS   # already importable: frame.py put tools/dairy on the path (at the end)
    path = os.path.join(frame.REPO, 'graphics', frame.KEY, 'card-%d.js' % n)
    lines = open(path, encoding='utf-8').read().split('\n')
    i = [k for k, l in enumerate(lines) if l.startswith('var CSS=')][0]
    rest = '\n'.join(lines[:i] + lines[i + 1:])
    pre, post = 'var CSS=', ".replace('__BG__',BGU);"
    assert lines[i].endswith(post)
    css = json.loads(lines[i][len(pre):-len(post)])
    for sel, body in re.findall(r'([^{}@]+)\{([^{}]*)\}', (Scaffold(frame.REPO).css + COMMON_CSS + frame.ENGINE_CSS + frame.SHELL_CSS + frame.PHONE_CSS + PHONE_CSS + FIELD_CSS + common.CSS).replace('"JetBrains Mono",ui-monospace,monospace', 'var(--mn)')):
        cls = re.findall(r'\.([a-zA-Z][\w-]*)', sel)
        rule = sel + '{' + body + '}'
        # the module nav is hidden at every width, so the rules that only style its items (.ni, .bi, the company mark) go
        if cls and set(cls) & NAV_ONLY and set(cls) <= NAV_ONLY | {'shot', 'ph', 'nar', 'on', 'fakehover'} and css.count(rule) == 1:
            css = css.replace(rule, '')
            continue
        if cls and all(not re.search(r'(?<![\w-])' + re.escape(c) + r'(?![\w-])', rest) for c in cls) and css.count(rule) == 1:
            css = css.replace(rule, '')
    lines[i] = pre + json.dumps(css) + post
    # one line helper functions from common.py (and fb) that no screen of this card calls are dropped as well, until none is left
    while True:
        text = '\n'.join(lines)
        dead = [k for k, l in enumerate(lines) if re.match(r'function (\w+)\(', l) and l.count('{') == l.count('}') and len(re.findall(r'(?<![\w.])' + re.match(r'function (\w+)\(', l).group(1) + r'\(', text)) == 1]
        if not dead:
            break
        for k in reversed(dead):
            del lines[k]
    out = '\n'.join(lines)
    open(path, 'w', encoding='utf-8').write(out)
    return len(out.encode())


def main(nums):
    assert frame.PHONE_JS.count(PHONE_STRIP_OLD) == 1
    frame.PHONE_JS = frame.PHONE_JS.replace(PHONE_STRIP_OLD, PHONE_STRIP_NEW)
    for n in nums:
        m = importlib.import_module('card%d' % n)
        st = frame.studio(**m.STUDIO)
        assert st.count('<dd>Depends on your plan</dd>') == 1
        st = st.replace('<dd>Depends on your plan</dd>', '<dd>' + GET_HELP + '</dd>')
        win = frame.shell(COMPANY, SUB) + m.WIN
        eng = frame.ENGINE_JS
        for old, new in getattr(m, 'ENGINE_PATCH', []):   # per card timing, for example card 3 types its lot sooner
            assert frame.ENGINE_JS.count(old) == 1
            frame.ENGINE_JS = frame.ENGINE_JS.replace(old, new)
        try:
            css = ':host{--mn:"JetBrains Mono",ui-monospace,monospace}' + (PHONE_CSS + FIELD_CSS + common.CSS + m.CSS).replace('"JetBrains Mono",ui-monospace,monospace', 'var(--mn)')
            size = frame.build(n, m.SUMMARY, m.ARIA, win, css, XW_JS + FB_JS + common.JS + m.JS, m.STEPS, st, shell=True, phone=True)
        finally:
            frame.ENGINE_JS = eng
        size = prune(n)
        print('graphics/cold-storage-inventory-management-software/card-%d.js  %d bytes (%.1f KB)' % (n, size, size / 1024))
        assert size < 65000, 'card %d is over 65 KB (65,000 bytes)' % n


if __name__ == '__main__':
    main([int(a) for a in sys.argv[1:]] or [1, 2, 3, 4])
