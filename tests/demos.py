"""Exercise demos and upcoming intervals in isolated Chromium tabs."""
from datetime import datetime, timezone
import os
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


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=which('chromium'))
    day_one(browser)
    for w, h in [(390, 844), (320, 568), (667, 375), (1440, 900)]:
        test(browser, w, h, reduced=w == 320)
    browser.close()
