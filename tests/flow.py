"""Run against a local static server. All storage lives in disposable Chromium contexts."""
import json
import os
from datetime import datetime, timezone
from shutil import which

from playwright.sync_api import sync_playwright

URL = os.environ.get('TIMER_URL', 'http://127.0.0.1:3000/')
OLD = {'2026-07-27': {'week': 1, 'day': 1, 'at': 1785182400000}}
SEED = dict(hiitProgress=json.dumps(OLD), hiitProgramStart='2026-07-27',
            hiitScheduleVersion='6', hiitSoundOn='false', hiitVibrateOn='false')


def run(browser, width, height):
    mobile = width < 800
    page = browser.new_page(viewport=dict(width=width, height=height), is_mobile=mobile,
                            has_touch=mobile, timezone_id='America/New_York')
    errors = []
    page.on('pageerror', lambda err: errors.append(err))
    page.set_default_timeout(6000)
    page.clock.install(time=datetime(2026, 7, 28, 15, tzinfo=timezone.utc))
    page.goto(URL)
    page.evaluate('seed=>Object.assign(localStorage,seed)', SEED)
    page.reload()
    page.clock.pause_at(datetime(2026, 7, 28, 15, 1, tzinfo=timezone.utc))
    loc = page.locator
    text = lambda selector: loc(selector).inner_text().lower()
    stored = lambda: page.evaluate('({...localStorage})')
    def press(selector):
        target = loc(selector).first
        if mobile:
            target.tap()
        else:
            target.click()
    act = lambda name: press('[data-action="'+name+'"]')
    tab = lambda name: press('nav [data-tab="'+name+'"]')
    assert stored() == SEED
    assert 'week 1' in text('.kicker') and 'day 2' in text('.kicker')
    assert loc('.playlist').get_attribute('href').endswith('lift/pl.u-Zmbl3RGS0zVxllp')
    tab('Progress')
    assert 'day 1' in text('.history')
    tab('Exercises')
    loc('input').fill('kb swings')
    press('[data-ex]')
    assert 'hinge' in text('dialog')
    act('close')
    tab('Calendar')
    act('next')
    assert 'august' in text('.month-title')
    act('prev')
    press('[data-date="2026-07-29"]')
    assert 'rest day' in text('.empty')
    tab('Today')
    act('settings')
    act('restart')
    press('dialog .secondary')
    assert stored() == SEED
    press('main [data-option=Sound]')
    press('main [data-option=Vibrate]')
    page.reload()
    assert stored()['hiitSoundOn'] == stored()['hiitVibrateOn'] == 'true'
    act('start')
    assert 'get ready' in text('h1')
    page.clock.run_for(3000)
    assert text('h1') == 'kb swings' and text('.clock') == '0:45'
    act('pause')
    page.clock.run_for(7000)
    assert text('.clock') == '0:45'
    act('pause')
    page.clock.run_for(45000)
    assert text('h1') == 'rest' and text('.clock') == '0:30'
    assert 'double hand' in text('.up-next')
    page.clock.run_for(30000)
    assert text('h1') == 'double hand dead cleans'
    act('forward')
    assert text('h1') == 'rest'
    act('back')
    act('cue')
    assert loc('dialog').is_visible()
    act('close')
    assert 'paused' in text('.phase')
    act('pause')
    page.clock.run_for(2000)
    page.reload()
    assert 'paused' in text('.phase') and text('.clock') == '0:58'
    act('pause')
    page.clock.fast_forward(60000)
    assert 'paused' in text('.phase') and text('.clock') == '0:58'
    act('exit')
    act('discard')
    assert json.loads(stored()['hiitProgress']) == OLD
    print(width, 'settings, controls, work, rest, suspension gap and recovery OK', flush=True)
    act('start')
    # Play the entire plan, including side changes, automatic rests and final save.
    page.clock.run_for(45000+3000+30000+60000+30000+3*(45000+30000))
    assert 'right' in text('.phase') and 'offset push' in text('h1')
    page.clock.run_for(45000)
    assert 'switch sides' in text('h1')
    page.clock.run_for(30000)
    assert 'left' in text('.phase')
    page.clock.run_for(45000+30000+45000+30000+45000+30000+30000)
    assert 'round rest' in text('h1') and text('.clock') == '1:00'
    page.clock.run_for(2*(60000+450000+270000))
    assert 'workout complete' in text('h1')
    page.reload()
    assert 'completed' in text('.kicker')
    tab('Progress')
    assert loc('.history .row').count() == 2
    saved = json.loads(stored()['hiitProgress'])
    assert saved['2026-07-27'] == OLD['2026-07-27']
    assert saved['2026-07-28']['seconds'] == 2283, saved
    assert not errors, errors
    print(width, 'full automatic session, reload and history OK', flush=True)
    page.context.close()


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=which('chromium'))
    for size in [(390,844),(1440,900)]:
        run(browser,*size)
    browser.close()
