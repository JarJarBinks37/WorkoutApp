"""Exercise demos and upcoming intervals in isolated Chromium tabs."""
from datetime import datetime, timezone
import os
from pathlib import Path
from hashlib import sha256
from PIL import Image
from shutil import which
from playwright.sync_api import sync_playwright

URL = os.environ.get('TIMER_URL', 'http://127.0.0.1:3000/')


def test(browser, width, height, reduced=False):
    mobile = width < 800
    page = browser.new_page(viewport=dict(width=width, height=height), is_mobile=mobile,
                            has_touch=mobile, reduced_motion='reduce' if reduced else 'no-preference')
    errors = []
    page.on('pageerror', lambda error: errors.append(error))
    page.set_default_timeout(5000)
    page.clock.install(time=datetime(2026, 7, 27, 15, tzinfo=timezone.utc))
    page.goto(URL)
    page.clock.pause_at(datetime(2026, 7, 27, 15, 1, tzinfo=timezone.utc))
    find = page.locator

    def click(selector):
        if mobile:
            find(selector).tap()
        else:
            find(selector).click()

    def check_screen():
        assert page.evaluate('document.body.scrollWidth') <= width
        assert page.evaluate('document.body.scrollHeight') <= height
        assert page.evaluate("document.querySelector('.controls').getBoundingClientRect().bottom") <= height

    def demo(file):
        img = find('main .demo img')
        assert img.get_attribute('src').endswith(file)
        img.evaluate('el=>el.decode()')
        assert img.evaluate('el=>el.naturalWidth') > 0

    # Navigate from the normal entry point, through the first R/L exercise.
    click('[data-action=start]')
    for _ in range(9):
        click('[data-action=forward]')
    assert find('h1').inner_text() == 'Dead Stop Swings'
    assert find('.up-next').is_hidden() and not find('.up-next').text_content()
    check_screen()
    if reduced:
        demo('swing-still.webp')
        click('main .demo')
    demo('dead-stop-swings.webp')
    click('main .demo')
    demo('swing-still.webp')
    page.clock.run_for(1100)
    assert find('.clock').inner_text() == '0:59'
    click('main .demo')
    click('h1 button')
    assert find('dialog').is_visible()
    assert find('dialog img').count() == 1
    click('dialog .primary')
    assert 'Paused' in find('.phase').text_content()
    click('[data-action=pause]')
    demo('dead-stop-swings.webp')
    click('[data-action=forward]')
    check_screen()
    assert find('.demo').count() == 0
    assert 'Right side' in find('.up-next').text_content()
    assert 'Offset Reverse Lunge' in find('.up-next').inner_text()
    click('.up-next button')
    assert 'Offset Reverse Lunge' in find('dialog h2').inner_text()
    click('dialog .primary')
    click('[data-action=forward]')
    assert find('.up-next').is_hidden()
    assert find('main .demo').get_attribute('data-side') == 'Right'
    demo('knee-drive-still.webp')
    check_screen()
    click('[data-action=forward]')
    assert 'Left side' in find('.up-next').text_content()
    click('.up-next button')
    assert find('dialog .demo').get_attribute('data-side') == 'Left'
    click('dialog .primary')
    click('[data-action=forward]')
    assert find('main .demo').get_attribute('data-side') == 'Left'
    assert find('main .demo img').evaluate('el => getComputedStyle(el).transform.startsWith("matrix(-1")')
    check_screen()
    click('h1 button')
    assert find('dialog .demo').get_attribute('data-side') == 'Left'
    assert 'Left side' in find('dialog .accent').inner_text()
    click('dialog .primary')
    assert not errors, errors
    page.context.close()
    print(width, height, 'passed', flush=True)


def day_one(browser):
    page = browser.new_page(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
    errors = []
    page.on('pageerror', lambda error: errors.append(error))
    page.set_default_timeout(5000)
    page.clock.install(time=datetime(2026, 7, 27, 15, tzinfo=timezone.utc))
    page.goto(URL)
    page.clock.pause_at(datetime(2026, 7, 27, 15, 1, tzinfo=timezone.utc))
    find = page.locator
    find('[data-action=start]').tap()

    # Keep simulated callbacks within the timer's 4s suspension threshold.
    def advance(seconds):
        for _ in range(seconds // 3):
            page.clock.fast_forward(3000)

    moves = [
        ('cobra-dog', 60, False), ('diamond-child', 60, False), ('lunge-twist', 60, True),
        ('dead-stop-swings', 60, False), ('knee-drive', 60, True), ('lunge-pulses', 30, True),
        ('offset-pushup', 45, True), ('forward-row', 60, True), ('half-burpee', 30, False)
    ]
    advance(3)
    for cycle in range(2):
        for index, (clip, duration, sided) in enumerate(moves):
            for side in (['Right', 'Left'] if sided else ['']):
                if cycle or index or side == 'Left':
                    assert find('.up-next').is_visible() and find('.demo').count() == 0
                    advance(60 if index == 0 else 30)
                assert find('.up-next').is_hidden()
                assert find('.demo').get_attribute('data-side') == side
                image = find('main .demo img')
                assert image.get_attribute('src').endswith(f'/{clip}.webp')
                image.evaluate('img => img.decode()')
                assert find('h1').inner_text() == image.get_attribute('alt').removesuffix(' demonstration')
                assert find('.controls').evaluate('el=>el.getBoundingClientRect().bottom <= innerHeight')
                advance(duration)
    assert 'Workout complete' in find('h1').inner_text()
    page.reload()
    assert 'Completed' in find('.kicker').inner_text().title()
    assert page.evaluate("JSON.parse(localStorage.hiitProgress)['2026-07-27'].seconds") == 2283
    assert not errors, errors
    page.context.close()
    print('Both rounds and reload passed', flush=True)


DAY_TWO = [
    ('KB Swings', 'kb-swings', 45),
    ('Double Hand Dead Cleans', 'double-hand-dead-clean', 60),
    ('Goblet Squat to Press', 'goblet-squat-press', 45),
    ('Rotational Reverse Lunges', 'rotational-reverse-lunge', 45),
    ('High Plank Leans', 'high-plank-leans', 45),
    ('Offset Push-Ups', 'offset-pushup', 45),
    ('Alt Bear Crawl Rows', 'alt-bear-crawl-rows', 45),
    ('Half Burpees', 'half-burpee', 45),
    ('Cross Body Mtn Climbers', 'cross-body-mtn-climbers', 30),
]


def still(clip):
    return ('swing' if clip == 'kb-swings' else clip) + '-still'


def decode_day_two():
    directory = Path(__file__).resolve().parents[1] / 'assets' / 'demos'
    for _, clip, _ in DAY_TWO:
        with Image.open(directory / (clip + '.webp')) as loop, \
                Image.open(directory / (still(clip) + '.webp')) as pose:
            assert loop.info['loop'] == 0 and loop.n_frames >= 24, clip
            assert max(loop.size) <= 520 and loop.size == pose.size, clip
            assert pose.n_frames == 1 and pose.mode == loop.mode == 'RGBA', clip
            assert pose.getchannel('A').getextrema() == (0, 255)
            duration = 0
            unique = set()
            for i in range(loop.n_frames):
                loop.seek(i)
                loop.load()
                duration += loop.info['duration']
                alpha = loop.getchannel('A')
                left, top, right, bottom = alpha.getbbox()
                assert 0 < left < right < loop.width and 0 < top < bottom < loop.height, (clip, i)
                unique.add(sha256(alpha.tobytes()).digest())
            # WebP may combine identical frames at a deliberate hold.
            assert len(unique) >= 24 and abs(duration * 24 / 1000 - round(duration * 24 / 1000)) < .05
            assert duration >= 1000 * loop.n_frames / 24 - 2
    print('Day 2 animated frames, alpha margins, timings and stills passed', flush=True)


def day_two(browser, width, height):
    mobile = width < 800
    page = browser.new_page(viewport=dict(width=width, height=height), is_mobile=mobile,
                            has_touch=mobile, reduced_motion='reduce' if mobile else 'no-preference')
    errors = []
    page.on('pageerror', lambda error: errors.append(error))
    page.on('response', lambda r: errors.append(r.url) if r.status >= 400 else None)
    page.set_default_timeout(6000)
    page.clock.install(time=datetime(2026, 7, 28, 15, tzinfo=timezone.utc))
    page.goto(URL)
    page.clock.pause_at(datetime(2026, 7, 28, 15, 1, tzinfo=timezone.utc))
    find = page.locator
    click = page.tap if mobile else page.click

    def capture(key):
        if os.getenv('DEMO_CAPTURE_DIR'):
            page.screenshot(path=Path(os.environ['DEMO_CAPTURE_DIR']) / f'{width}-{key}.png')

    def check_image(scope, file, side=''):
        image = find(scope + ' .demo img')
        assert image.get_attribute('src') == 'assets/demos/' + file + '.webp'
        image.evaluate('img => img.decode()')
        assert image.is_visible() and image.evaluate('img => img.naturalWidth > 0')
        mirrored = image.evaluate('img => getComputedStyle(img).transform.startsWith("matrix(-1")')
        assert mirrored == (side == 'Left')
        assert find(scope + ' .demo').get_attribute('data-side') == side
        if find(scope + ' .demo.still').count():
            assert find(scope + ' .demo .play').evaluate('''icon => {
              const r = icon.getBoundingClientRect();
              const frame = icon.parentElement.getBoundingClientRect();
              return r.right <= innerWidth && r.left >= frame.right - 1;
            }''')

    click('nav [data-tab=Exercises]')
    for name, clip, _ in DAY_TWO:
        find('input').fill(name)
        find('.results .row').filter(has_text=name).first.click()
        assert find('dialog h2').inner_text() == name
        check_image('dialog', still(clip) if mobile else clip)
        if clip == 'double-hand-dead-clean':
            assert 'floor between your feet' in find('dialog .cue').inner_text()
        capture('library-' + clip)
        click('dialog .demo')
        check_image('dialog', clip if mobile else still(clip))
        click('dialog .primary')
    find('input').fill('Full Push-Ups')
    click('.results .row')
    assert find('dialog .cue').inner_text() and not find('dialog .demo').count()
    click('dialog .primary')
    page.emulate_media(reduced_motion='no-preference')
    click('nav [data-tab=Today]')
    click('[data-action=start]')
    for name, clip, seconds in DAY_TWO:
        for side in (['Right', 'Left'] if clip == 'offset-pushup' else ['']):
            assert find('.up-next button').inner_text() == name
            assert not find('main .demo').count()
            click('.up-next button')
            check_image('dialog', clip, side)
            click('dialog .primary')
            assert 'Paused' in find('.phase').text_content()
            click('[data-action=pause]')
            click('[data-action=forward]')
            assert find('h1').inner_text() == name
            assert find('.clock').inner_text() == f'{seconds // 60}:{seconds % 60:02}'
            check_image('main', clip, side)
            assert page.evaluate('document.body.scrollWidth <= innerWidth && document.body.scrollHeight <= innerHeight')
            assert find('.controls').evaluate('el => el.getBoundingClientRect().bottom <= innerHeight')
            capture('work-' + clip + side)
            click('main .demo')
            check_image('main', still(clip), side)
            page.clock.run_for(1000)
            assert find('.clock').inner_text() == f'0:{seconds-1:02}'
            click('main .demo')
            click('h1 button')
            check_image('dialog', clip, side)
            click('dialog .primary')
            assert 'Paused' in find('.phase').text_content()
            check_image('main', still(clip), side)
            click('[data-action=pause]')
            check_image('main', clip, side)
            click('[data-action=forward]')
    assert find('h1').inner_text() == 'Round rest' and find('.clock').inner_text() == '1:00'
    assert find('.up-next button').inner_text() == 'KB Swings'
    page.evaluate("""() => {
      Object.defineProperty(document, 'hidden', {configurable: true, value: true});
      document.dispatchEvent(new Event('visibilitychange'));
      delete document.hidden;
      document.dispatchEvent(new Event('visibilitychange'));
    }""")
    assert 'Paused' in find('.phase').text_content()
    page.reload()
    assert 'Paused' in find('.phase').text_content() and find('.clock').inner_text() == '1:00'
    click('[data-action=pause]')
    click('[data-action=forward]')
    check_image('main', 'kb-swings')
    assert 'Round 2 of 3' in find('.timer-head').text_content()
    assert not errors, errors
    page.context.close()
    print(width, 'Day 2 library, work, rests, both sides, recovery and second round passed', flush=True)


decode_day_two()
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=which('chromium'))
    day_two(browser, 320, 568)
    day_two(browser, 1440, 900)
    day_one(browser)
    for w, h in [(390, 844), (320, 568), (667, 375), (1440, 900)]:
        test(browser, w, h, reduced=w == 320)
    browser.close()
