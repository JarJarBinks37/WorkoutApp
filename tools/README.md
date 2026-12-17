# Movement artwork

The app loads transparent 480 × 480 animated WebP files from `assets/practice` on demand. Each movement ID in `catalog.js` has a loop and a representative still. The original Week 1 Day 1 and swing loops in `assets/demos` come from WorkoutApp revision `ae98697`. The movement trainer is an independently modeled approximation of that character. The original rig was unavailable.

## Rebuild

Run from the repository root with Python 3.11+, NumPy, Pillow with animated WebP support and a C++ compiler. The app needs none of these at runtime.

```sh
mkdir -p work assets/practice
g++ -O3 -shared -fPIC tools/shade.cpp -o work/shade.so
python tools/sheet.py push dog weighted ison
python tools/export.py push dog
```

The sheet command writes both end poses to `work/view.png`. Omit movement IDs from the export command to rebuild all 40 loops. The exporter fits one camera across the full sequence so the framing stays fixed. Run `python tests/library.py` with Playwright and Chromium to check the rendered assets and user flows.

## Visual reference review

The uploaded brief supplied the movement definitions. Instagram access failed at the network gateway. The following online sources were used for visual comparison only. No third-party footage ships with the app.

| Material reviewed | What it informed |
| --- | --- |
| [Push-up footage](https://github.com/LaCodeXman/Pushup-form-analysis/blob/HEAD/pushup_final_correct.mp4) | Shoulder, hip and heel alignment during descent, planted hands and toe support |
| [Downward dog footage](https://github.com/mayankgandhi/YogaVision/blob/HEAD/YogaVision_CoreML/YogaVideoClassifier/DownwardDog/DownwardDog_1.mp4) | High hip position, long arms and fixed hand and foot placement |
| [Squat footage](https://github.com/lewhunt/react-fitness-app/blob/HEAD/src/videos/squats.mp4) | Knee tracking and stance only. The source uses a load and the practice is unloaded. |
| [Free Exercise DB photographs](https://github.com/yuhonas/free-exercise-db/tree/main/exercises) | Cat stretch, child’s pose, kneeling hip flexor, standing toe touch, pullover, parallel-bar dip, vacuum, push-up and butterfly setups |
| [Exercise loops](https://github.com/hasaneyldrm/exercises-dataset/tree/main/videos) | 0662 push-up, 0814 dip, 0375 and 0433 pullover, 2571 frog stretch, 3360 crawl, 3212 toe touch, 3302 handstand, 0585 extension, 3662 pike to cobra and 0864 external rotation |

Treat the variants as illustrations of the written cues. In particular, the rotation reference is standing, the extension reference uses a machine, the handstand reference is unsupported and the butterfly photo is unloaded. They do not establish exact setup, resistance or range of motion for the requested adaptations. Prioritize checking the Ison Butterfly cuffs and cable path, weighted butterfly placement, supported dumbbell rotation, seated hip switches, squat foot switches and handstand leg separation against the original reels. The remaining practices were modeled from the brief without a one-to-one footage comparison.
