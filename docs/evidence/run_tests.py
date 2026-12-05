"""Local automated checks. Run from the repository root: python docs/evidence/run_tests.py"""
import functools, http.server, pathlib, re, threading
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(ROOT / 'src')))
threading.Thread(target=server.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{server.server_port}/'

failed = []

def check(name, ok):
    if not ok:
        failed.append(name)
    print(('PASS ' if ok else 'FAIL ') + name)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('response', lambda r: r.status >= 400 and errors.append(r.url))
    page.goto(URL)
    for lang, word in (('ru', 'Образование'), ('kk', 'Білім'), ('en', 'Education')):
        page.click(f'[data-testid=lang-{lang}]')
        check(f'language {lang}', page.get_attribute('html', 'lang') == lang and page.inner_text('#education-h') == word)
    page.click('[data-testid=lang-kk]'); page.reload()
    check('language remembered', page.get_attribute('html', 'lang') == 'kk')
    names = page.eval_on_selector_all('[data-section]', 'e => e.map(x => x.dataset.section)')
    check('all data-section blocks', set(names) == {'intro', 'education', 'subjects', 'activities', 'projects', 'plans', 'contact', 'privacy'})
    keys = page.evaluate('Object.values(I18N).map(o => Object.keys(o).sort().join())')
    check('same keys in all languages', len(set(keys)) == 1)
    links = page.eval_on_selector_all('a[href^="http"]', 'e => e.map(x => x.href)')
    check('external links use https', all(u.startswith('https://') for u in links))
    check('no page errors or missing files', not errors)
    page.screenshot(path=str(ROOT / 'docs/evidence/desktop_kk.png'), full_page=True)
    mobile = browser.new_page(viewport={'width': 375, 'height': 740})
    mobile.goto(URL)
    for lang in ('en', 'ru', 'kk'):
        mobile.click(f'[data-testid=lang-{lang}]')
        check(f'no horizontal scroll at 375 px ({lang})', mobile.evaluate('document.documentElement.scrollWidth <= 375'))
        mobile.screenshot(path=str(ROOT / f'docs/evidence/mobile_{lang}.png'))
    mobile.click('[data-testid=menu]')
    check('menu opens', mobile.is_visible('#nav'))
    mobile.click('#nav a[href="#education"]')
    check('menu closes after choosing a section', not mobile.is_visible('#nav') and mobile.url.endswith('#education'))
    # Additional checks: cases not covered by the first version
    extra = browser.new_page()
    requests = []
    extra.on('request', lambda r: requests.append(r.url))
    extra.goto(URL)
    check('no external resources loaded', all(u.startswith(URL) or u.startswith('data:') for u in requests))
    check('charset, viewport and title present', extra.evaluate('document.characterSet') == 'UTF-8' and extra.locator('meta[name=viewport]').count() == 1 and bool(extra.title()))
    extra.click('[data-testid=lang-ru]')
    check('title and description are translated', extra.title() == extra.evaluate('I18N.ru.title') and extra.get_attribute('meta[name=description]', 'content') == extra.evaluate('I18N.ru.desc'))
    check('all data-i18n keys exist', extra.evaluate("[...document.querySelectorAll('[data-i18n]')].every(e => e.dataset.i18n in I18N.en)"))
    check('section links have targets', extra.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].every(a => document.querySelector(a.getAttribute('href')))"))
    contact = extra.inner_text('#contact')
    check('contact: https profile link, no phone number', extra.locator('#contact a[href^="https://github.com/"]').count() == 1 and not re.search(r'\+?\d[\d\s()-]{8,}\d', contact))
    extra.evaluate("localStorage.setItem('lang', 'xx')"); extra.reload()
    check('unknown saved language falls back to English', extra.get_attribute('html', 'lang') == 'en')
    blocked = browser.new_page()
    failures = []
    blocked.on('pageerror', lambda e: failures.append(str(e)))
    blocked.add_init_script("Object.defineProperty(window, 'localStorage', {get() { throw new Error('blocked'); }})")
    blocked.goto(URL); blocked.click('[data-testid=lang-kk]')
    check('works when localStorage is blocked', blocked.get_attribute('html', 'lang') == 'kk' and not failures)
    plain = browser.new_context(java_script_enabled=False, viewport={'width': 375, 'height': 740}).new_page()
    plain.goto(URL)
    check('without JavaScript: English text and navigation visible', plain.is_visible('#nav') and 'Information Systems' in plain.inner_text('#intro'))
    kb = browser.new_page()
    kb.goto(URL)
    kb.keyboard.press('Tab')
    check('first Tab reaches the skip link', kb.evaluate("document.activeElement.className") == 'skip')
    kb.keyboard.press('Tab')
    outline = kb.evaluate("getComputedStyle(document.activeElement).outlineStyle")
    kb.keyboard.press('Enter')
    check('language works from the keyboard with visible focus', outline == 'solid' and kb.get_attribute('html', 'lang') == 'kk')
    narrow = browser.new_page(viewport={'width': 320, 'height': 640})
    narrow.goto(URL)
    for lang in ('en', 'ru', 'kk'):
        narrow.click(f'[data-testid=lang-{lang}]')
        check(f'no horizontal scroll at 320 px ({lang})', narrow.evaluate('document.documentElement.scrollWidth <= 320'))
    # Checks for the accepted review findings
    rv = browser.new_page(viewport={'width': 375, 'height': 740})
    rv.goto(URL)
    rv.click('[data-testid=menu]'); rv.keyboard.press('Escape')
    check('R-02 Escape closes menu and returns focus', not rv.is_visible('#nav') and rv.evaluate("document.activeElement.dataset.testid") == 'menu')
    rv.keyboard.press('Tab')
    check('R-01 focus outline colour', rv.evaluate("getComputedStyle(document.activeElement).outlineColor") == 'rgb(154, 91, 0)')
    nojs = browser.new_context(java_script_enabled=False).new_page()
    nojs.goto(URL)
    check('R-03 language buttons hidden without JavaScript', not nojs.is_visible('[data-testid=lang-ru]'))
    check('R-05 Content-Security-Policy present', rv.locator('meta[http-equiv="Content-Security-Policy"]').count() == 1)
    check('R-07 completed and current courses listed separately', rv.locator('#done li').count() == 2 and rv.locator('#current li').count() == 3)
    browser.close()
server.shutdown()
source = (ROOT / 'src/js/i18n.js').read_text(encoding='utf-8')
check('no TODO placeholders left', 'TODO' not in source)
raise SystemExit(1 if failed else 0)
