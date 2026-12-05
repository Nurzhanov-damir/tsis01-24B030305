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

def check(name, ok):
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
    browser.close()
server.shutdown()
source = (ROOT / 'src/js/i18n.js').read_text(encoding='utf-8')
check('no TODO placeholders left', 'TODO' not in source)
