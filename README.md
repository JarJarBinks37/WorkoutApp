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
python3 tests/demos.py
python3 tests/library.py
```

The flow test uses disposable browser contexts and an accelerated clock. It covers both viewport sizes, previous-format storage, audio and vibration preferences, schedule navigation, search, pauses, reload, missed callbacks, side changes, round breaks, automatic completion and persistence.

On iPhone, check Safari and the Home Screen version. Start your own music before starting the timer. Check audible cues with music, try locking and unlocking, and confirm that a hidden session returns paused. Check screen wake with Low Power Mode off and on. iOS Safari generally lacks the Vibration API.

Manrope and Lucide are bundled with licenses in `assets/`.

## Exercise library

The Exercises tab opens two collections. **Exercises** contains the 111 exercises from the six-week plan. **Movements** contains 40 standalone practices with cues and demos. Switching collections keeps their searches and filters separate. Browsing movements leaves the program and history unchanged.

Movement definitions and body areas live in `catalog.js`. Each movement loads its loop or reduced-motion still from `assets/practice` when opened. See [movement artwork](tools/README.md) for sources and rebuild instructions. The library test also requires Pillow with animated WebP support.

## Transparent exercise demos

Tap the exercise name during work or the upcoming exercise during rest to pause and read its cue. The exercise library uses the same cue sheet. Tap a moving demo to switch to a still without pausing the interval. Reduced Motion starts on the still.

Every exercise on Days 1 and 2 of Week 1 has a 3D demo. See [Day 2 rendering instructions](tools/README.md#week-1-day-2) to regenerate the new clips. The five unilateral demos show the right side by default and mirror for left intervals, including when you open the upcoming form cue during rest. Matching movements on other days reuse these clips. Exercises without a matching clip keep their written cues.

To add trainer footage, start with a short seamless loop with a transparent background. For a green-screen source, remove the color in an editor first and export with an alpha channel. Preserve the entire athlete and bell throughout the movement. Convert an alpha-bearing source to an animated WebP and a still with FFmpeg, using a representative timestamp for the pose.

```sh
ffmpeg -i clip.mov -an -vf "fps=24,scale=520:520:force_original_aspect_ratio=decrease,format=yuva420p" -c:v libwebp_anim -quality 82 -loop 0 assets/demos/movement.webp
ffmpeg -ss 0.8 -i clip.mov -frames:v 1 -vf "scale=520:520:force_original_aspect_ratio=decrease,format=yuva420p" -c:v libwebp -quality 86 assets/demos/movement-still.webp
```

Use the right side for unilateral demos. Register the base filename (e.g. `movement`) in `demos.js` against the exact exercise name without the R/L suffix. Both swings share `swing-still.webp`. Check the loop against the movement and both light and dark backgrounds before shipping. Run `python3 tests/demos.py` against the local server to check the timer, form cue and rest screens.
