"""Check both library sections against a running local server."""
import os
from hashlib import sha256
from pathlib import Path
from shutil import which

from PIL import Image
from playwright.sync_api import sync_playwright

URL = os.environ.get('TIMER_URL', 'http://127.0.0.1:3000/')
ASSETS = Path(__file__).resolve().parents[1] / 'assets' / 'practice'


def check_assets(items):
    hashes = set()
    for item in items:
        key = item['id']
        path = ASSETS / f'{key}.webp'
        with Image.open(path) as loop, Image.open(ASSETS / f'{key}-still.webp') as still:
            assert loop.n_frames >= 24 and still.size == loop.size and still.mode == 'RGBA'
            start = loop.tobytes()
            loop.seek(loop.n_frames // 2)
            assert loop.tobytes() != start
        hashes.add(sha256(path.read_bytes()).digest())
    assert len(hashes) == 40


def check(browser, width, height):
    mobile = width < 800
    page = browser.new_page(viewport=dict(width=width, height=height),
                            is_mobile=mobile, has_touch=mobile)
    page.set_default_timeout(6000)
    errors = []
    page.on('pageerror', lambda err: errors.append(str(err)))
    page.goto(URL)
    loc = page.locator
    click = page.tap if mobile else page.click
    state = page.evaluate('JSON.stringify(localStorage)')
    click('nav [data-tab=Exercises]')
    exercises = '[data-collection=Exercises]'
    movements = '[data-collection=Movements]'
    for selector in [exercises, movements]:
        assert loc(selector).evaluate('''btn => {
          const r = btn.getBoundingClientRect();
          return r.left >= 0 && r.right <= innerWidth && r.bottom <= innerHeight;
        }''')
    assert loc(exercises).get_attribute('aria-pressed') == 'true'
    assert loc('[data-ex]').count() == 111 and loc('[data-move]').count() == 0
    items = page.evaluate("""async () => {
      const { movements, primaryArea, bodyAreas } = await import('./catalog.js');
      const { PROGRAM, parseExercise, EXERCISE_CUES } = await import('./program.js');
      const names = new Set(Object.values(PROGRAM).flatMap(week =>
        Object.values(week).flatMap(day => day.ex.map(e => parseExercise(e).name))));
      if (names.size !== 111 || [...names].some(n => !EXERCISE_CUES[n] ||
          !bodyAreas.includes(primaryArea[n]))) throw Error('Incomplete workout catalog');
      if (movements.some(m => !bodyAreas.includes(m.area) || names.has(m.name) || !m.cue))
        throw Error('Invalid movement catalog');
      return movements;
    }""")
    assert len(items) == len({m['name'] for m in items}) == 40
    if mobile:
        check_assets(items)
    query, category = loc('main input'), loc('main select')
    for word in ['KB swings', 'kettlebell swings', 'KB-swings']:
        query.fill(word)
        assert loc('.results .name').count() == 1
        assert loc('.results .name').inner_text().startswith('KB Swings')
    category.select_option('Swings, Cleans & Hip Hinge')
    click('[data-ex]')
    assert loc('dialog img').get_attribute('src') == 'assets/demos/kb-swings.webp'
    page.keyboard.press('Escape')
    click(movements)
    assert loc(movements).get_attribute('aria-pressed') == 'true'
    assert query.input_value() == category.input_value() == ''
    assert loc('[data-ex]').count() == 0 and loc('[data-move]').count() == 40
    assert not loc('main img').count()
    query.fill('push up')
    category.select_option('Chest')
    assert loc('.results .name').inner_text().startswith('Push-up')
    page.focus(exercises)
    page.keyboard.press('Enter')
    assert query.input_value() == 'KB-swings' and category.input_value() == 'Swings, Cleans & Hip Hinge'
    click(movements)
    assert query.input_value() == 'push up' and category.input_value() == 'Chest'
    query.fill('missing')
    assert loc('[role=status]').inner_text() == '0 movements'
    click('[data-action=clear]')
    query.fill('meditation')
    assert loc('.results .name').inner_text().startswith('Quiet breathing')
    query.fill('')
    for i, item in enumerate(items):
        selector = f'[data-move="{i}"]'
        loc(selector).evaluate("el=>el.scrollIntoView({block:'center'})")
        position = page.evaluate('scrollY')
        click(selector)
        assert loc('dialog h2').inner_text() == item['name']
        assert loc('dialog .cue').inner_text() == item['cue']
        assert loc('dialog').evaluate('el => el.scrollWidth <= el.clientWidth')
        image = loc('dialog .demo img')
        image.evaluate('img => img.decode()')
        assert image.get_attribute('src') == f"assets/practice/{item['id']}.webp"
        if item['id'] == 'ison':
            click('dialog .demo')
            assert image.get_attribute('src').endswith('ison-still.webp')
            click('dialog .demo')
        click('dialog .primary')
        assert loc(selector).evaluate('el=>document.activeElement===el')
        assert position == page.evaluate('scrollY')
    page.emulate_media(reduced_motion='reduce')
    page.focus('[data-move="0"]')
    page.keyboard.press('Enter')
    assert loc('dialog img').get_attribute('src').endswith('turn-still.webp')
    click('dialog .demo')
    assert loc('dialog img').get_attribute('src').endswith('/turn.webp')
    page.keyboard.press('Escape')
    assert state == page.evaluate('JSON.stringify(localStorage)')
    assert not errors, errors
    page.context.close()
    print(width, 'both collections, filters, cues and 40 demos passed', flush=True)


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=which('chromium'))
    check(browser, 320, 568)
    check(browser, 1440, 900)
    browser.close()
