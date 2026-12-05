"""Shared setup for the size audit: contexts, views, helpers. Read-only use of the built app."""
import json
BASE = 'http://localhost:8773'
CHROME = '/usr/bin/google-chrome'
SIZES = {
  'phone-portrait':  dict(viewport={'width':390,'height':844}, device_scale_factor=2, has_touch=True, is_mobile=True),
  'phone-landscape': dict(viewport={'width':844,'height':390}, device_scale_factor=2, has_touch=True, is_mobile=True),
  'ipad-portrait':   dict(viewport={'width':820,'height':1180}, device_scale_factor=2, has_touch=True, is_mobile=True),
  'ipad-landscape':  dict(viewport={'width':1180,'height':820}, device_scale_factor=2, has_touch=True, is_mobile=True),
  'laptop':          dict(viewport={'width':1366,'height':768}, device_scale_factor=1),
  'projector':       dict(viewport={'width':1920,'height':1080}, device_scale_factor=1),
}
VIEWS = {
  1: ('Scale (default)', '/', None),
  2: ('Scale, Position All', '/?pos=all', None),
  3: ('Scale, run chosen', '/', 'run'),
  4: ('Scale, Filter open', '/?more=1', None),
  5: ('Scale, Positions list', '/?list=pos', None),
  6: ('Chord Voicing (cards)', '/?p=chord&cv=voicing', None),
  7: ('Chord Voicing (rows)', '/?p=chord&cv=voicing&cview=rows', None),
  8: ('Chord All positions', '/?p=chord&cv=all', None),
  9: ('Chord In key', '/?p=chord&cv=inkey', None),
  10: ('Identify (empty)', '/?p=identify', None),
  11: ('Identify, open C', '/?p=identify', 'openC'),
  12: ('Modes', '/?p=modes', None),
  13: ('Settings open', '/', 'settings'),
  14: ('Saved', '/', 'saved'),
  15: ('Help', '/', 'help'),
}

def new_context(browser, size, theme='dark', neck=None, hand=None, dots=None):
    ctx = browser.new_context(**SIZES[size])
    ls = {'ft:theme': theme}
    if neck: ls['ft:neck'] = neck
    if hand: ls['ft:hand'] = hand
    if dots: ls['ft:dots'] = dots
    js = "try{localStorage.clear();" + "".join(f"localStorage.setItem({json.dumps(k)},{json.dumps(v)});" for k, v in ls.items()) + "}catch(e){}"
    ctx.add_init_script(js)
    return ctx

FIRST_RUN_ROW = """() => { const el = [...document.querySelectorAll('tbody tr, [role=row], .acard')].find(e => {
  const r = e.getBoundingClientRect(); const k = Object.keys(e).find(k => k.startsWith('__reactProps'));
  return r.width > 0 && r.height > 0 && k && e[k].onClick && !e.closest('.neck'); }); if (el) { el.scrollIntoView({block:'center'}); } return !!el; }"""

def click_first_run(page):
    ok = page.evaluate(FIRST_RUN_ROW)
    el = page.evaluate_handle("""() => [...document.querySelectorAll('tbody tr, [role=row], .acard')].find(e => {
      const r = e.getBoundingClientRect(); const k = Object.keys(e).find(k => k.startsWith('__reactProps'));
      return r.width > 0 && r.height > 0 && k && e[k].onClick && !e.closest('.neck'); })""")
    el.as_element().click()
    page.evaluate("window.scrollTo(0,0)")
    page.wait_for_timeout(300)
    return ok

def tap(page, sel):
    page.locator(sel).first.click()

def goto_view(page, v):
    name, q, act = VIEWS[v]
    page.goto(BASE + q)
    page.wait_for_selector('.head', timeout=10000)
    page.wait_for_timeout(500)
    if act == 'run':
        click_first_run(page)
    elif act == 'openC':
        for t in ['4-3', '3-2', '2-0', '1-1', '0-0']:
            page.locator(f'[data-tap="{t}"]').first.click()
            page.wait_for_timeout(80)
        page.evaluate("window.scrollTo(0,0)")
    elif act == 'settings':
        page.locator('[data-settings]').first.click()
    elif act == 'saved':
        page.locator('[data-savedbtn]').first.click()
    elif act == 'help':
        page.locator('.hbtns button', has_text='Help').first.click()
    page.wait_for_timeout(400)
    page.evaluate("window.scrollTo(0,0)")
    page.wait_for_timeout(100)
