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
    assert find('.demo').count() == 0 and find('.up-next').is_hidden()
    check_screen()
    click('[data-action=forward]')
    assert 'Left side' in find('.up-next').text_content()
    assert not errors, errors
    page.context.close()
    print(width, height, 'passed', flush=True)


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=which('chromium'))
    for w,h in [(390,844), (320,568), (667,375), (1440,900)]:
        test(browser, w, h, reduced=w == 320)
    browser.close()
