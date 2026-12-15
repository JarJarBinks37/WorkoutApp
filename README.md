# Kettlebell HIIT Timer

Serve the repository root with `python3 -m http.server 3000` and open [the app](http://localhost:3000/) or [the phone preview](http://localhost:3000/preview.html). Both use the same browser storage. On Vercel this is a static site with no build command, API, accounts or runtime packages. Keep the JS modules, CSS, assets and PDF beside the HTML as checked in.

## Program

[Workout.pdf](Workout.pdf) defines the 24 workouts. The app keeps the previous exercise order and round counts. Week 1 Day 3 uses the PDF's 40 seconds for Weighted Horse Stance Pulses. The first version used 45 seconds. Week 5 Day 2 truncates the ladder name at “REA…”, so the app retains “Reach”. Settings and Progress both link to these notes in the app.

The PDF leaves the following conventions open. These follow the original app.

- Count down for 3 seconds. Each R/L movement runs for the listed duration on the right, then again on the left.
- Rest 30 seconds between exercises or sides, 60 seconds between rounds, and finish immediately after the last interval.
- Train Monday, Tuesday, Thursday and Friday. Use July 27, 2026 as the default anchor and cycle after six weeks. Dates use the device's local calendar. Confirming a restart anchors Day 1 to today or the next training day and keeps history.

## Persistence and timer behavior

An update must keep the same origin, including scheme, hostname and port. A separate preview or a different browser has its own data. There is no cloud sync. The app reads the existing localStorage keys directly.

- `hiitProgress` maps each selected YYYY-MM-DD to `{ week, day, at }`. New entries also include `seconds` spent in the session, including countdown and rests but excluding pauses and skipped time. For older entries, minutes use the original planned durations. Repeating a date prompts before starting and updates that day's entry on completion.
- `hiitProgramStart` and `hiitScheduleVersion` preserve existing schedules. A version mismatch never forces a reset.
- `hiitSoundOn` and `hiitVibrateOn` keep the original string booleans. `hiitAwakeOn` controls the screen wake lock request.
- `hiitActiveSession` is a per-tab sessionStorage checkpoint. Hiding or freezing the page pauses the timer. A reload with the checkpoint available restores a paused session. A discarded tab or cleared browser data can lose the checkpoint. Wake lock, Web Audio and vibration depend on device support and power settings.

## Checks

Use Node 22.7 or newer. The optional PDF test requires Python with pdfplumber. The browser test uses Python Playwright and Chromium with a running local server. Neither test dependency ships in the app.

```sh
node tests/sequence.mjs
python3 tests/check_program.py
python3 tests/flow.py
```

The flow test uses disposable browser contexts and an accelerated clock. It covers both viewport sizes, previous-format storage, audio and vibration preferences, schedule navigation, search, pauses, reload, missed callbacks, side changes, round breaks, automatic completion and persistence.

On iPhone, check Safari and the Home Screen version. Start the Lift playlist before starting the timer. Check audible cues with music, try locking and unlocking, and confirm that a hidden session returns paused. Check screen wake with Low Power Mode off and on. iOS Safari generally lacks the Vibration API.

Manrope and Lucide are bundled with licenses in `assets/`.
