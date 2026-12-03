#!/usr/bin/env python3
"""Build graphics/medical-devices/card-1.js to card-4.js from card1.py to card4.py.

Copied from tools/jewelry/build.py (the distilleries build plus the read only field). Uses the shared Watch and Try it frame in tools/electronics/frame.py (the
Brewery scaffold at 716 by 640, Studio badge and popover, Replay, ghost cursor, captions, ripple hotspots, visibility
observer, aria live region) with the app shell (SHELL) and the phone layout (PHONE). The shared frame is never edited;
on top of it, for medical devices:
  * medical device modules in the shell (hidden, so the window shows only the app screen with its breadcrumb and header);
  * the Studio popover's "Get help" row says "From the Sutton team" (no plan wording);
  * no step arrows and no status pill at any width; the Watch and Try it toggle, Replay, the ghost cursor, the ripple
    and the prompts inside the window stay;
  * on the phone stage a 10 px strip of photo under the window, 40 px top bar controls, an icon only Studio chip
    under 430 px, and a short detail list (xw()) so no phone screen has an empty band;
  * the read only field (fb()): every card starts from one prefilled, read only input and the button beside it;
  * prune() drops scaffold CSS rules a card never uses.
Before writing anything, every number in the brief is asserted in numbers_check.py.
Run from anywhere: python3 tools/medical-devices/build.py [card numbers]"""
import importlib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(os.path.dirname(HERE), 'electronics'))
import frame  # noqa: E402
import numbers_check  # noqa: E402,F401  (asserts the brief's sums on import)

frame.KEY = 'medical-devices'
frame.LABEL = 'Medical devices'
COMPANY, SUB = 'Brightwater Medical', 'Single use devices'
GET_HELP = 'From the Sutton team'

# the app shell's modules for a device maker (id, label, icon path)
frame.MODS = [('inv', 'Inventory', '<path d="M2.5 5.2L8 2.5l5.5 2.7v5.6L8 13.5l-5.5-2.7z M2.5 5.2L8 8l5.5-2.8M8 8v5.5"/>'),
              ('pro', 'Production', '<circle cx="8" cy="9" r="4"/><path d="M6 5l2-2.5L10 5"/>'),
              ('trc', 'Traceability', '<circle cx="3.5" cy="8" r="1.6"/><circle cx="12.5" cy="4" r="1.6"/><circle cx="12.5" cy="12" r="1.6"/><path d="M5.1 8h2.4M7.5 8l3.4-3.6M7.5 8l3.4 3.6"/>'),
              ('sal', 'Sales', '<path d="M2.5 8.6V2.5h6.1l5 5-6.1 6.1z"/><circle cx="5.4" cy="5.4" r="1"/>'),
              ('pur', 'Purchasing', '<path d="M1.8 2.5h2l1.6 7.5h7l1.4-5.2H4.6"/><circle cx="6.2" cy="12.6" r="1"/><circle cx="11.6" cy="12.6" r="1"/>'),
              ('qlt', 'Quality', '<path d="M8 2l5 2v4c0 3-2.2 5-5 6-2.8-1-5-3-5-6V4z"/><path d="M5.8 8l1.6 1.6L10.4 6.6"/>')]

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
 '.xw{display:none}.shot.ph .xw{display:block}.shot.ph.nar .xw .row:nth-child(n+3){display:none}.xw .row{grid-template-columns:1fr auto;font-size:10px}.xw .row span:last-child{font-family:"JetBrains Mono",ui-monospace,monospace}'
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

# a short detail list each card appends to its phone screens, so they have no empty band: three rows on phone
# stages 430 px and wider, two below that
XW_JS = "function xw(rows){return '<div class=\"xw\"><div class=\"cd\">'+rows.map(function(r){return '<div class=\"row\"><span>'+r[0]+'</span><span>'+r[1]+'</span></div>';}).join('')+'</div></div>';}\n"


def prune(n):
    """Drop rules of the shared Brewery scaffold CSS whose classes this card never uses (its markup and script are
    searched as plain text, so anything named anywhere is kept). Only this card's file changes; the shared frame
    does not. Keeps each card near the 65 KB target."""
    from gfx_scaffold import Scaffold   # already importable: frame.py put tools/dairy on the path (at the end)
    path = os.path.join(frame.REPO, 'graphics', frame.KEY, 'card-%d.js' % n)
    lines = open(path, encoding='utf-8').read().split('\n')
    i = [k for k, l in enumerate(lines) if l.startswith('var CSS=')][0]
    rest = '\n'.join(lines[:i] + lines[i + 1:])
    pre, post = 'var CSS=', ".replace('__BG__',BGU);"
    assert lines[i].endswith(post)
    css = json.loads(lines[i][len(pre):-len(post)])
    for sel, body in re.findall(r'([^{}@]+)\{([^{}]*)\}', Scaffold(frame.REPO).css):
        cls = re.findall(r'\.([a-zA-Z][\w-]*)', sel)
        rule = sel + '{' + body + '}'
        if cls and all(c not in rest for c in cls) and css.count(rule) == 1:
            css = css.replace(rule, '')
    lines[i] = pre + json.dumps(css) + post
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
            css = ':host{--mn:"JetBrains Mono",ui-monospace,monospace}' + (PHONE_CSS + FIELD_CSS + m.CSS).replace('"JetBrains Mono",ui-monospace,monospace', 'var(--mn)')
            size = frame.build(n, m.SUMMARY, m.ARIA, win, css, XW_JS + FB_JS + m.JS, m.STEPS, st, shell=True, phone=True)
        finally:
            frame.ENGINE_JS = eng
        size = prune(n)
        print('graphics/medical-devices/card-%d.js  %.1f KB' % (n, size / 1024))
        assert size < 80 * 1024, 'card %d is over 80 KB' % n


if __name__ == '__main__':
    main([int(a) for a in sys.argv[1:]] or [1, 2, 3, 4])
