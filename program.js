/* ================= PROGRAM DATA ================= */
/* [durationSeconds, "Exercise Name"] ; trailing "(R/L)" marks a per-side exercise */
const PROGRAM = {
  1: {
    1: {
      rounds: 2,
      ex: [
        [60, 'Cobra into Downward Dog'],
        [60, 'Diamond Hand Cobra → Child Pose'],
        [60, 'Lunge T-Spine Twist (R/L)'],
        [60, 'Dead Stop Swings'],
        [60, 'Offset Reverse Lunge w/ Knee Drive (R/L)'],
        [30, 'Cross-Load Reverse Lunge Pulses (R/L)'],
        [45, 'Offset Push-Ups (R/L)'],
        [60, 'Leaning Forward Rows (R/L)'],
        [30, 'Half Burpees'],
      ],
    },
    2: {
      rounds: 3,
      ex: [
        [45, 'KB Swings'],
        [60, 'Double Hand Dead Cleans'],
        [45, 'Goblet Squat to Press'],
        [45, 'Rotational Reverse Lunges'],
        [45, 'High Plank Leans'],
        [45, 'Offset Push-Ups (R/L)'],
        [45, 'Alt Bear Crawl Rows'],
        [45, 'Half Burpees'],
        [30, 'Cross Body Mtn Climbers'],
      ],
    },
    3: {
      rounds: 3,
      ex: [
        [60, 'Toe Taps → Cobra → Pulse Push-up'],
        [60, 'Lunge T-Spine Twist (R/L)'],
        [60, 'Dead Stop Swing → High Plank'],
        [40, 'Weighted Horse Stance Pulses'],
        [30, 'Squat Jumps'],
        [30, 'Isometric Reverse Lunge (R/L)'],
        [30, 'Single Leg Lunge Jumps (R/L)'],
        [45, 'Single Side Chest Press w/ Crunch (R/L)'],
        [45, 'Flutter Kicks'],
      ],
    },
    4: {
      rounds: 3,
      ex: [
        [60, 'Deep Squat Rotations'],
        [60, 'Bear Crawl Knee Extensions'],
        [45, 'Alt HALO w/ Rotation'],
        [60, 'Squat into HALO'],
        [60, 'Rotational Front Lunges (R/L)'],
        [45, 'Rotational Reverse Lunges'],
        [30, 'Side Plank Rotations (R/L)'],
        [45, 'Cross Body Mtn Climbers'],
      ],
    },
  },
  2: {
    1: {
      rounds: 3,
      ex: [
        [60, 'Cobra into Downward Dog'],
        [60, 'Quad Stretch → Glute Raise'],
        [45, 'Single Side Swing (R/L)'],
        [45, 'Squat Thruster (R/L)'],
        [45, 'Overhead Alt March (R/L)'],
        [45, 'Offset Push-Ups (R/L)'],
        [45, 'Alt Renegade Rows'],
        [30, 'Burpees'],
      ],
    },
    2: {
      rounds: 3,
      ex: [
        [60, 'Deep Squat Taps'],
        [60, 'Rotational Lunges'],
        [45, 'Alt Reverse Lunges (R/L)'],
        [60, '2 Woodchoppers → Goblet Squat Pulse (R/L)'],
        [45, 'Elbow in Elbow Out Row (R/L)'],
        [60, 'Dead Stop Swing → High Plank'],
        [30, 'Diamond Push-Up Pulses (Knees)'],
      ],
    },
    3: {
      rounds: 3,
      ex: [
        [60, 'Cobra into Downward Dog'],
        [60, 'Lunge T-Spine Twist (R/L)'],
        [60, 'Dead Stop Swing → High Plank'],
        [45, 'Rotational Reverse Lunge'],
        [30, 'Isometric Tip-Toe Lunge Hold (R/L)'],
        [20, 'Single Leg Lunge Jumps (R/L)'],
        [30, 'Low Squat Hold Tip Toe'],
        [30, 'Half Burpees'],
        [45, 'Two Curls → Two Overhead Extensions'],
      ],
    },
    4: {
      rounds: 3,
      ex: [
        [60, 'Cobra into Downward Dog'],
        [60, 'Low Plank → Downward Dog'],
        [45, 'Alt HALO w/ Rotation'],
        [45, 'Rotational Squat Thruster (R/L)'],
        [45, 'Rotational Front Lunges (R/L)'],
        [45, 'Half Kneeling Windmills (R/L)'],
        [45, 'Kneeling Around The Worlds'],
        [45, 'Turkish Half Get Up Crunch (R/L)'],
      ],
    },
  },
  3: {
    1: {
      rounds: 3,
      ex: [
        [60, 'Diamond Hand Cobra → Child Pose'],
        [45, 'Squat → Pullover'],
        [45, 'Overhead Lunges (R/L)'],
        [60, '2 Woodchoppers → Goblet Squat Pulse (R/L)'],
        [45, 'Bear Crawl Rows → Renegade Rows (R/L)'],
        [45, 'Reaches Low Plank High Plank'],
        [60, '3 Chest Press + 3 Toe Taps'],
      ],
    },
    2: {
      rounds: 3,
      ex: [
        [60, 'Cobra into Downward Dog'],
        [60, 'Lunge T-Spine Twist (R/L)'],
        [60, 'Hand to Hand Swings'],
        [60, 'Offset Reverse Lunge w/ Knee Drive (R/L)'],
        [45, 'Rotational Standing Shoulder Press (R/L)'],
        [45, 'Offset Push-Up → Renegade Row (R/L)'],
        [45, 'KB Swings'],
      ],
    },
    3: {
      rounds: 3,
      ex: [
        [60, 'Tip Toe Ribcage Squats'],
        [60, 'Butterfly → Quad Extensions'],
        [60, 'Single Side Swing (R/L)'],
        [45, 'Squat → Pullover'],
        [30, 'Tip Toe Low Squat Jumps'],
        [30, 'Isometric Lunge Pass-Throughs (R/L)'],
        [20, 'Reverse Lunge Jumps'],
        [60, 'Bear Crawl Rows → Renegade Rows (R/L)'],
      ],
    },
    4: {
      rounds: 3,
      ex: [
        [60, 'Squat Pullover → 2 Rotational Lunges'],
        [60, 'Lateral Swings w/ Rotational Upper Press (R/L)'],
        [60, 'Rotational Squat Thruster (R/L)'],
        [45, 'Half Kneeling Windmills (R/L)'],
        [45, 'Alt HALO w/ Rotation'],
        [45, 'Russian Twist + Shoulder Press'],
      ],
    },
  },
  4: {
    1: {
      rounds: 2,
      ex: [
        [60, 'Cobra into Downward Dog'],
        [60, 'Deep Squat Rotations'],
        [120, '5 Swings → 5 Squat to Swings → 5 Squat to Raises'],
        [120, '1 Swing → 1 Clean → 1 Push Press (R/L)'],
        [60, 'Full Push-Ups'],
        [60, 'Elbow in Elbow Out Row (R/L)'],
      ],
    },
    2: {
      rounds: 3,
      ex: [
        [60, 'Dynamic Cat Cows'],
        [45, 'Dolphin Push-Ups'],
        [60, 'Rotational Lunge into HALO'],
        [45, 'Squat → Pullover'],
        [45, 'Overhead Reverse Lunges (R/L)'],
        [45, 'Overhead Alt March (R/L)'],
        [45, 'Overhead Lunges (R/L)'],
        [45, 'Single Side Chest Press w/ Glute Raise Hold (R/L)'],
        [45, 'V Sit + Heel Taps'],
        [45, '10 Flutter Kicks + 5 Bicycles'],
      ],
    },
    3: {
      rounds: 3,
      ex: [
        [60, 'Cobra into Downward Dog'],
        [60, 'Rotational Lunge into HALO'],
        [45, 'Squat Jump Clean to Press'],
        [45, 'Isometric Tip-Toe Lunge Hold (R/L)'],
        [45, 'Mike Tyson Jumps'],
        [45, 'Low Squat Hold Tip Toe'],
        [60, 'Squat → Pullover'],
        [45, 'Cross Body Crunch (R/L)'],
      ],
    },
    4: {
      rounds: 3,
      ex: [
        [120, 'Downward Dog → Forward Lunge Rotation'],
        [45, 'Side Plank Rotations (R/L)'],
        [45, 'Swing into Clean (R/L)'],
        [45, 'Lateral Swings w/ Rotational Upper Press (R/L)'],
        [45, 'Rotational Squat Thruster (R/L)'],
        [60, 'Rotational Front Lunges (R/L)'],
      ],
    },
  },
  5: {
    1: {
      rounds: 3,
      ex: [
        [120, '5 Swings → 5 Boxer Stance Thrust (R/L)'],
        [60, 'Offset Push-Up → Knee Tuck (R/L)'],
        [60, 'Bear Crawl Rows → Renegade Rows (R/L)'],
        [45, 'Low Plank High Plank Half Burpee'],
      ],
    },
    2: {
      rounds: 3,
      ex: [
        [120, 'Push-Up to Squat Press Ladder (Reach)'],
        [30, 'High Knees'],
        [120, '1 Swing → 1 Clean → 1 Push Press (R/L)'],
        [45, 'Squat Thruster (R/L)'],
        [45, 'Offset Push-Up → Renegade Row (R/L)'],
        [45, 'Bear Crawl Rows → Renegade Rows (R/L)'],
        [45, 'Low to High Plank Climbers'],
      ],
    },
    3: {
      rounds: 3,
      ex: [
        [60, 'Cobra into Downward Dog'],
        [45, 'Lunge T-Spine Twist (R/L)'],
        [45, '3 Sec Squat Hold w/ 3 Squat Jumps'],
        [45, 'Pullover → Sit-Up into Half Squat'],
        [45, 'Isometric Lunge Pass-Throughs (R/L)'],
        [30, 'Isometric Tip-Toe Lunge Hold (R/L)'],
        [30, 'Single Leg Lunge Jumps (R/L)'],
        [45, 'Single Side Chest Press w/ Knee Tuck (R/L)'],
        [30, 'KB Weighted Boat Hold'],
      ],
    },
    4: {
      rounds: 3,
      ex: [
        [60, '2 Squats + 2 Rotations'],
        [45, 'Hip 90/90 Elbow Rotations (R/L)'],
        [45, 'Lateral Swings w/ Rotational Upper Press (R/L)'],
        [45, 'Rotational Standing Shoulder Press (R/L)'],
        [45, 'Rotational Front Lunges (R/L)'],
        [45, 'Half Kneeling Windmills (R/L)'],
        [45, '3 Point Rotational Hammer Curls'],
        [45, '1 Kettle Push-Up → 1 Jumping Squat'],
      ],
    },
  },
  6: {
    1: {
      rounds: 2,
      ex: [
        [60, 'Cobra into Downward Dog'],
        [45, 'Lunge T-Spine Twist (R/L)'],
        [60, '1 Swing → 1 Clean → 1 Push Press (R/L)'],
        [45, 'Rotational Lunge into HALO'],
        [30, 'Isometric Lunge Pass-Throughs (R/L)'],
        [20, 'Single Leg Lunge Jumps (R/L)'],
        [60, 'Alt Renegade Rows'],
        [45, 'Close Grip + Wide Grip Push-Up'],
        [60, 'Chest Press w/ Crunch'],
        [45, 'Turkish Half Get Up Crunch (R/L)'],
        [45, 'Half Hollow Body Hold'],
      ],
    },
    2: {
      rounds: 2,
      ex: [
        [60, 'Cobra → Downward Dog'],
        [60, 'Quad Stretch → Glute Raise'],
        [60, '5 Swings → 5 High Pulls'],
        [60, 'Squat Curl → Pullover'],
        [60, 'Row Into High Squat High Pull (R/L)'],
        [60, 'Bottoms Up Reverse Lunge Press (R/L)'],
        [60, 'Around The World Reverse Lunges'],
        [60, 'Single Side Chest Press w/ Knee Tuck (R/L)'],
        [60, 'Knuckle Compression Lift Hold'],
      ],
    },
    3: {
      rounds: 3,
      ex: [
        [60, 'Cobra → Downward Dog'],
        [60, 'Diamond Hand Cobra → Child Pose'],
        [60, 'High Pull Swings (R/L)'],
        [30, 'Overhead Isometric Lunge Hold (R/L)'],
        [30, 'Overhead Reverse Lunges (R/L)'],
        [60, 'Low Plank High Plank Half Burpee'],
        [60, 'Mike Tyson Burpees (2 Push-Ups)'],
        [45, 'Isometric Tip-Toe Lunge Hold (R/L)'],
      ],
    },
    4: {
      rounds: 2,
      ex: [
        [60, 'Cobra into Downward Dog'],
        [60, 'Lunge T-Spine Twist (R/L)'],
        [90, 'H2H Clean + Squat Thruster'],
        [45, 'High Pull Swings (R/L)'],
        [45, 'Rotational Front Lunges (R/L)'],
        [45, 'Rotational Swing Clean (R/L)'],
        [45, 'Rotational Squat Thruster (R/L)'],
        [45, 'Rotational Lunge into HALO'],
        [45, 'Side Plank Rotations (R/L)'],
      ],
    },
  },
};

const EXERCISE_REST = 30;
const ROUND_REST = 60;
const SIDE_REST = 30; // rest inserted between Right and Left of the same exercise
const GET_READY_SECONDS = 3;

/* ================= HELPERS ================= */
function parseExercise(raw) {
  const dur = raw[0];
  let name = raw[1];
  const sided = /\(R\/L\)\s*$/i.test(name);
  if (sided) name = name.replace(/\s*\(R\/L\)\s*$/i, '').trim();
  return { dur, name, sided };
}

const EXERCISE_GROUPS = [
  {
    title: 'Warm-Up & Mobility',
    items: [
      'Butterfly → Quad Extensions',
      'Cobra into Downward Dog',
      'Cobra → Downward Dog',
      'Deep Squat Rotations',
      'Deep Squat Taps',
      'Diamond Hand Cobra → Child Pose',
      'Dolphin Push-Ups',
      'Downward Dog → Forward Lunge Rotation',
      'Dynamic Cat Cows',
      'Low Plank → Downward Dog',
      'Quad Stretch → Glute Raise',
      'Tip Toe Ribcage Squats',
      'Toe Taps → Cobra → Pulse Push-up',
    ],
  },
  {
    title: 'Core & Rotation',
    items: [
      '10 Flutter Kicks + 5 Bicycles',
      '2 Squats + 2 Rotations',
      'Bear Crawl Knee Extensions',
      'Cross Body Crunch',
      'Cross Body Mtn Climbers',
      'Flutter Kicks',
      'Half Hollow Body Hold',
      'High Plank Leans',
      'Hip 90/90 Elbow Rotations',
      'KB Weighted Boat Hold',
      'Knuckle Compression Lift Hold',
      'Low Plank High Plank Half Burpee',
      'Low to High Plank Climbers',
      'Lunge T-Spine Twist',
      'Pullover → Sit-Up into Half Squat',
      'Reaches Low Plank High Plank',
      'Russian Twist + Shoulder Press',
      'Side Plank Rotations',
      'Turkish Half Get Up Crunch',
      'V Sit + Heel Taps',
    ],
  },
  {
    title: 'Swings, Cleans & Hip Hinge',
    items: [
      '1 Swing → 1 Clean → 1 Push Press',
      '5 Swings → 5 Boxer Stance Thrust',
      '5 Swings → 5 High Pulls',
      '5 Swings → 5 Squat to Swings → 5 Squat to Raises',
      'Dead Stop Swing → High Plank',
      'Dead Stop Swings',
      'Double Hand Dead Cleans',
      'H2H Clean + Squat Thruster',
      'Hand to Hand Swings',
      'High Pull Swings',
      'KB Swings',
      'Rotational Swing Clean',
      'Row Into High Squat High Pull',
      'Single Side Swing',
      'Swing into Clean',
    ],
  },
  {
    title: 'Legs, Squats & Lunges',
    items: [
      '3 Sec Squat Hold w/ 3 Squat Jumps',
      'Alt Reverse Lunges',
      'Around The World Reverse Lunges',
      'Bottoms Up Reverse Lunge Press',
      'Cross-Load Reverse Lunge Pulses',
      'Goblet Squat to Press',
      'High Knees',
      'Isometric Lunge Pass-Throughs',
      'Isometric Reverse Lunge',
      'Isometric Tip-Toe Lunge Hold',
      'Low Squat Hold Tip Toe',
      'Mike Tyson Jumps',
      'Offset Reverse Lunge w/ Knee Drive',
      'Overhead Isometric Lunge Hold',
      'Overhead Lunges',
      'Overhead Reverse Lunges',
      'Reverse Lunge Jumps',
      'Rotational Front Lunges',
      'Rotational Lunge into HALO',
      'Rotational Lunges',
      'Rotational Reverse Lunge',
      'Rotational Reverse Lunges',
      'Rotational Squat Thruster',
      'Single Leg Lunge Jumps',
      'Squat Curl → Pullover',
      'Squat Jump Clean to Press',
      'Squat Jumps',
      'Squat Pullover → 2 Rotational Lunges',
      'Squat Thruster',
      'Squat into HALO',
      'Squat → Pullover',
      'Tip Toe Low Squat Jumps',
      'Weighted Horse Stance Pulses',
    ],
  },
  {
    title: 'Chest & Push',
    items: [
      '1 Kettle Push-Up → 1 Jumping Squat',
      '3 Chest Press + 3 Toe Taps',
      'Burpees',
      'Chest Press w/ Crunch',
      'Close Grip + Wide Grip Push-Up',
      'Diamond Push-Up Pulses (Knees)',
      'Full Push-Ups',
      'Half Burpees',
      'Mike Tyson Burpees (2 Push-Ups)',
      'Offset Push-Up → Knee Tuck',
      'Offset Push-Up → Renegade Row',
      'Offset Push-Ups',
      'Push-Up to Squat Press Ladder (Reach)',
      'Single Side Chest Press w/ Crunch',
      'Single Side Chest Press w/ Glute Raise Hold',
      'Single Side Chest Press w/ Knee Tuck',
    ],
  },
  {
    title: 'Back & Pull',
    items: [
      'Alt Bear Crawl Rows',
      'Alt Renegade Rows',
      'Bear Crawl Rows → Renegade Rows',
      'Elbow in Elbow Out Row',
      'Leaning Forward Rows',
    ],
  },
  {
    title: 'Shoulders & Arms',
    items: [
      '2 Woodchoppers → Goblet Squat Pulse',
      '3 Point Rotational Hammer Curls',
      'Alt HALO w/ Rotation',
      'Half Kneeling Windmills',
      'Kneeling Around The Worlds',
      'Lateral Swings w/ Rotational Upper Press',
      'Overhead Alt March',
      'Rotational Standing Shoulder Press',
      'Two Curls → Two Overhead Extensions',
    ],
  },
];
const EXERCISE_TO_GROUP = {};
EXERCISE_GROUPS.forEach((g) =>
  g.items.forEach((name) => {
    EXERCISE_TO_GROUP[name] = g.title;
  }),
);

const EXERCISE_CUES = {
  'Butterfly → Quad Extensions':
    'Sit with soles together, then extend one leg straight to stretch the hamstring — keep your back tall, don’t round forward.',
  'Cobra into Downward Dog':
    'Press through your palms, lift your hips up and back into an inverted V — let your heels reach toward the floor.',
  'Cobra → Downward Dog': 'Lift your chest up into cobra, then hips up and back into downward dog.',
  'Deep Squat Rotations':
    'Sink into a deep squat, knees tracking over toes, then rotate your torso side to side reaching one arm up.',
  'Deep Squat Taps':
    'Hold a deep squat position and tap the floor in front of you — keep your chest up and heels down.',
  'Diamond Hand Cobra → Child Pose':
    'Press into a diamond-hand cobra stretch, then sit back onto your heels into child’s pose.',
  'Dolphin Push-Ups':
    'Forearms on the floor, hips high — rock forward over your elbows and back, like a forearm plank push-up.',
  'Downward Dog → Forward Lunge Rotation':
    'From downward dog, step one foot forward into a lunge and rotate your torso open toward the front leg.',
  'Dynamic Cat Cows':
    'On hands and knees, alternate arching your spine up (cat) and dipping it down (cow) with your breath.',
  'Low Plank → Downward Dog':
    'Flow from a low forearm plank up into downward dog, pressing your hips toward the ceiling.',
  'Quad Stretch → Glute Raise':
    'Pull one heel to your glute for a quad stretch, then squeeze that glute to lift your hip.',
  'Tip Toe Ribcage Squats':
    'Rise onto your toes in a squat stance and rotate your ribcage side to side — stay light and controlled.',
  'Toe Taps → Cobra → Pulse Push-up':
    'Tap your toes back, flow into a cobra stretch, then pulse a small push-up at the top.',

  '10 Flutter Kicks + 5 Bicycles':
    'Keep your lower back pressed to the floor — small controlled flutter kicks, then bicycle your knees toward opposite elbows.',
  '2 Squats + 2 Rotations':
    'Two bodyweight squats, then two standing torso rotations — keep your core braced through both.',
  'Bear Crawl Knee Extensions':
    'From a bear crawl position, extend one leg straight back without letting your hips sag or twist.',
  'Cross Body Crunch':
    'Crunch up bringing your elbow toward the opposite knee — rotate from your ribs, not by yanking your neck.',
  'Cross Body Mtn Climbers':
    'In a plank, drive one knee across toward the opposite elbow — keep your hips low and core tight.',
  'Flutter Kicks':
    'Lower back pressed flat to the floor, small quick alternating leg kicks just above the ground.',
  'Half Hollow Body Hold':
    'Lower back glued to the floor, shoulders and legs lifted slightly — brace like someone’s about to poke your stomach.',
  'High Plank Leans':
    'In a high plank, shift your weight forward past your hands and back — keep a straight line from head to heels.',
  'Hip 90/90 Elbow Rotations':
    'Sit in a 90/90 hip position and rotate your torso, driving your elbow toward the floor.',
  'KB Weighted Boat Hold':
    'Sit balanced on your tailbone, knees bent, holding the kettlebell steady at your chest — chest up, don’t round.',
  'Knuckle Compression Lift Hold':
    'Hold a plank on your knuckles, squeezing everything tight — imagine pulling your elbows toward your feet.',
  'Low Plank High Plank Half Burpee':
    'Move from forearm plank to high plank and back, then add a half burpee hop — keep your hips level throughout.',
  'Low to High Plank Climbers':
    'Walk from forearm plank to high plank one arm at a time without letting your hips twist or sway.',
  'Lunge T-Spine Twist':
    'In a lunge, rotate your upper back toward your front leg, reaching your arm up and around.',
  'Pullover → Sit-Up into Half Squat':
    'Pull the kettlebell overhead and back, then sit up and stand into a half squat in one flowing motion.',
  'Reaches Low Plank High Plank':
    'From a low plank, reach one arm forward, then press up to high plank — control the movement, don’t rush.',
  'Russian Twist + Shoulder Press':
    'Rotate side to side with the kettlebell at your chest, then press it overhead — keep your feet grounded or lifted for more challenge.',
  'Side Plank Rotations':
    'Hold a side plank and rotate your top arm under your body and back up toward the ceiling.',
  'Turkish Half Get Up Crunch':
    'Lying down, press the kettlebell straight up, then crunch up toward it — keep your arm locked out the whole time.',
  'V Sit + Heel Taps':
    'Balance on your tailbone in a V shape, then lower to tap your heels down without rounding your back.',

  '1 Swing → 1 Clean → 1 Push Press':
    'Swing the bell, clean it to your shoulder, then press it overhead — reset your hinge between each rep.',
  '5 Swings → 5 Boxer Stance Thrust':
    'Five hip-hinge swings, then five hip thrusts from a staggered boxer stance — drive through your heels.',
  '5 Swings → 5 High Pulls':
    'Five swings, then five high pulls — pull your elbow high and back like starting a lawnmower.',
  '5 Swings → 5 Squat to Swings → 5 Squat to Raises':
    'Chain swings with squats — hinge for the swing, squat for the others, keep your back flat throughout.',
  'Dead Stop Swing → High Plank':
    'Swing from a dead stop on the floor, then step back into a high plank — hinge, don’t squat, to start the swing.',
  'Dead Stop Swings':
    'Start each rep with the bell resting on the floor — hike it back, then snap your hips forward to swing.',
  'Double Hand Dead Cleans':
    'Drive through your hips. Catch one bell close to your chest with both hands. Reset it on the floor between your feet.',
  'H2H Clean + Squat Thruster':
    'Clean the bell hand-to-hand, then squat and drive it overhead in one smooth thruster.',
  'Hand to Hand Swings':
    'Swing the bell and release it briefly at the top of the arc to catch with the other hand — stay hinged, not squatted.',
  'High Pull Swings':
    'As the bell reaches chest height, pull your elbow up and back — like starting a lawnmower with the bell as the cord.',
  'KB Swings':
    'Hinge at the hips, not the knees — let the bell float weightless to chest height, don’t muscle it up with your arms.',
  'Rotational Swing Clean':
    'Swing and clean the bell while rotating your torso — let your hips lead the rotation, not your arms.',
  'Row Into High Squat High Pull':
    'Row the bell to your ribs, then stand into a high squat and pull it up and back.',
  'Single Side Swing':
    'One-arm swing — let your hips do the work, keep your shoulder packed down so the arm doesn’t get yanked.',
  'Swing into Clean':
    'Swing the bell up, then guide it into rack position at your shoulder as it comes back down — soft catch, not a slam.',

  '3 Sec Squat Hold w/ 3 Squat Jumps':
    'Hold the bottom of a squat for 3 seconds, then explode up into 3 quick squat jumps.',
  'Alt Reverse Lunges':
    'Step back into a lunge, alternating legs — keep your front knee stacked over your ankle.',
  'Around The World Reverse Lunges':
    'Step back into a lunge while circling the kettlebell around your body — stay balanced and controlled.',
  'Bottoms Up Reverse Lunge Press':
    'Hold the kettlebell upside down by the handle while lunging back and pressing — grip hard to keep it steady.',
  'Cross-Load Reverse Lunge Pulses':
    'Hold the bell at one shoulder, lunge back on the opposite leg, and pulse at the bottom.',
  'Goblet Squat to Press':
    'Hold the bell at your chest, squat down, then press it overhead as you stand.',
  'High Knees':
    'Drive your knees up toward chest height quickly — stay light on your feet, pump your arms.',
  'Isometric Lunge Pass-Throughs':
    'Hold a static lunge and pass the kettlebell under your front leg from hand to hand.',
  'Isometric Reverse Lunge':
    'Hold the bottom of a reverse lunge — front knee over ankle, back knee hovering just above the floor.',
  'Isometric Tip-Toe Lunge Hold':
    'Hold a lunge on the toes of your back foot — engage your core to stay balanced.',
  'Low Squat Hold Tip Toe':
    'Hold a deep squat while rising onto your toes — keep your chest up and core braced.',
  'Mike Tyson Jumps':
    'Quick lateral squat jumps side to side, staying low between reps like a boxer’s shuffle.',
  'Offset Reverse Lunge w/ Knee Drive':
    'Hold the bell on one side, lunge back, then drive that knee up to hip height as you stand.',
  'Overhead Isometric Lunge Hold':
    'Hold a lunge position with the bell locked out overhead — keep your ribs down, don’t let your back arch.',
  'Overhead Lunges':
    'Lunge forward or back while holding the bell locked out overhead — keep your arm stacked over your shoulder.',
  'Overhead Reverse Lunges':
    'Step back into a lunge with the bell pressed overhead — brace your core so you don’t lean.',
  'Reverse Lunge Jumps':
    'Step back into a lunge, then explode up and switch legs in the air — land soft and controlled.',
  'Rotational Front Lunges': 'Step forward into a lunge while rotating the kettlebell across your body.',
  'Rotational Lunge into HALO':
    'Lunge with a rotation, then circle the kettlebell around your head (HALO) as you stand.',
  'Rotational Lunges': 'Lunge while rotating your torso and the kettlebell toward your front leg.',
  'Rotational Reverse Lunge':
    'Step back into a lunge while rotating your torso and the bell toward the front leg.',
  'Rotational Reverse Lunges':
    'Step back into a lunge and rotate toward the front leg. Alternate sides, leading with your ribs.',
  'Rotational Squat Thruster':
    'Squat, then drive up into a rotational press, letting your hips and the bell rotate together.',
  'Single Leg Lunge Jumps':
    'Small hopping lunges on one working leg — stay controlled, don’t just bounce.',
  'Squat Curl → Pullover':
    'Squat down, curl the bell up, then pull it overhead and back in one continuous flow.',
  'Squat Jump Clean to Press':
    'Squat jump, then clean the bell to your shoulder and press it overhead as you land.',
  'Squat Jumps': 'Squat down and explode straight up — land soft with bent knees to absorb the impact.',
  'Squat Pullover → 2 Rotational Lunges':
    'Squat with a pullover reach, then perform two rotational lunges — keep the movement connected.',
  'Squat Thruster': 'Squat down, then drive up explosively and press the bell overhead in one motion.',
  'Squat into HALO': 'Squat down, then circle the kettlebell around your head as you stand up.',
  'Squat → Pullover': 'Squat down, then as you stand, pull the bell up and overhead in a wide arc.',
  'Tip Toe Low Squat Jumps': 'Small pulsing jumps from a low squat, staying on the balls of your feet.',
  'Weighted Horse Stance Pulses':
    'Wide squat stance, holding the bell low — small pulses, staying low the whole time.',

  '1 Kettle Push-Up → 1 Jumping Squat':
    'One push-up with hands on the kettlebell, then one explosive jumping squat — reset between each pair.',
  '3 Chest Press + 3 Toe Taps':
    'Three chest presses lying down, then three toe taps holding the bell overhead.',
  Burpees:
    'Squat, kick back to a plank, push-up, jump feet in, and jump up — keep it fast but controlled.',
  'Chest Press w/ Crunch':
    'Press the bell up from your chest, then crunch up as you lower it back down.',
  'Close Grip + Wide Grip Push-Up':
    'Alternate hand positions between reps — close grip hits triceps more, wide grip hits chest more.',
  'Diamond Push-Up Pulses (Knees)':
    'Hands close together under your chest, knees down if needed — small pulsing push-ups.',
  'Full Push-Ups':
    'Straight line from head to heels, lower your chest to the floor, push back up without sagging your hips.',
  'Half Burpees':
    'Squat, kick back to a plank, then jump your feet back in and stand — no push-up or jump at the top.',
  'Mike Tyson Burpees (2 Push-Ups)':
    'Standard burpee but with two push-ups at the bottom instead of one.',
  'Offset Push-Up → Knee Tuck':
    'One hand elevated on the kettlebell for the push-up, then tuck a knee toward your chest.',
  'Offset Push-Up → Renegade Row':
    'Push-up with one hand on the bell, then row the bell up to your ribs without twisting your hips.',
  'Offset Push-Ups':
    'One hand on the kettlebell, one on the floor — keep your hips square, don’t let them rotate.',
  'Push-Up to Squat Press Ladder (Reach)':
    'Push-up, then stand and squat-press the bell overhead with a reach — build the ladder rep by rep.',
  'Single Side Chest Press w/ Crunch':
    'Press the bell up from one side while lying down, then crunch — keep the working shoulder pinned down.',
  'Single Side Chest Press w/ Glute Raise Hold':
    'Press from one side while holding your hips lifted in a glute bridge.',
  'Single Side Chest Press w/ Knee Tuck':
    'Press the bell from one side while tucking the opposite knee toward your chest.',

  'Alt Bear Crawl Rows':
    'In a bear crawl position, row the kettlebell to your ribs one side at a time without rotating your hips.',
  'Alt Renegade Rows':
    'In a push-up plank over two kettlebells, row one side at a time — keep your hips square, don’t twist.',
  'Bear Crawl Rows → Renegade Rows':
    'Row from a bear crawl stance, then transition into a plank for renegade rows.',
  'Elbow in Elbow Out Row':
    'Row the bell with your elbow tucked in, then row again with your elbow flared out — feel the difference in your back.',
  'Leaning Forward Rows':
    'Hinge forward at the hips and row the bell to your ribs, squeezing your shoulder blade back.',

  '2 Woodchoppers → Goblet Squat Pulse':
    'Chop the bell diagonally across your body twice, then squat and pulse holding it at your chest.',
  '3 Point Rotational Hammer Curls':
    'Curl the bell with a neutral grip while rotating your torso through three points.',
  'Alt HALO w/ Rotation':
    'Circle the kettlebell around your head, alternating direction, while rotating your torso slightly.',
  'Half Kneeling Windmills':
    'From a half-kneeling position, press the bell up and hinge sideways, reaching your other hand to the floor.',
  'Kneeling Around The Worlds':
    'Kneeling tall, circle the kettlebell all the way around your torso, staying upright and braced.',
  'Lateral Swings w/ Rotational Upper Press':
    'Swing the bell side to side at hip height, then press it overhead with a slight rotation.',
  'Overhead Alt March':
    'Press the bell overhead and march in place, alternating knees — keep your arm locked and vertical.',
  'Rotational Standing Shoulder Press':
    'Press the bell overhead while rotating your torso into the press — drive from your legs and core.',
  'Two Curls → Two Overhead Extensions':
    'Two bicep curls, then two overhead triceps extensions — control the weight on the way down both times.',
};
const GROUP_TO_BODYZONE = {
  'Core & Rotation': ['core'],
  'Swings, Cleans & Hip Hinge': ['core', 'glutes', 'hamstrings', 'upper-back'],
  'Legs, Squats & Lunges': ['glutes', 'quads', 'hamstrings', 'calves'],
  'Chest & Push': ['chest', 'shoulders', 'arms'],
  'Back & Pull': ['upper-back', 'arms'],
  'Shoulders & Arms': ['shoulders', 'arms', 'upper-back'],
  // 'Warm-Up & Mobility' intentionally maps to no zone — it's general, not targeted
};

const BODY_ZONE_LABELS = {
  chest: 'Chest',
  shoulders: 'Shoulders',
  arms: 'Arms',
  'upper-back': 'Upper Back',
  core: 'Core',
  glutes: 'Glutes',
  quads: 'Quads',
  hamstrings: 'Hamstrings',
  calves: 'Calves',
};
const BODY_ZONE_ORDER = [
  'chest',
  'shoulders',
  'arms',
  'upper-back',
  'core',
  'glutes',
  'quads',
  'hamstrings',
  'calves',
];

function getBodyZones(dayData) {
  const zones = new Set();
  dayData.ex.forEach((raw) => {
    const group = EXERCISE_TO_GROUP[parseExercise(raw).name];
    const z = GROUP_TO_BODYZONE[group];
    if (z) z.forEach((zz) => zones.add(zz));
  });
  return BODY_ZONE_ORDER.filter((zone) => zones.has(zone));
}

export {
  PROGRAM,
  EXERCISE_GROUPS,
  EXERCISE_TO_GROUP,
  EXERCISE_CUES,
  BODY_ZONE_LABELS,
  getBodyZones,
  parseExercise,
};

export function sequence(plan) {
  const steps = [{ type: 'ready', duration: GET_READY_SECONDS, round: 1, index: 0 }];
  for (let round = 1; round <= plan.rounds; round++) {
    plan.ex.map(parseExercise).forEach(({ name, sided, dur }, index) => {
      const work = { type: 'work', round, index, name, duration: dur };
      if (index) steps.push({ type: 'rest', round, index, duration: EXERCISE_REST });
      else if (round > 1)
        steps.push({ type: 'rest', round, index, duration: ROUND_REST, roundRest: true });
      if (sided) {
        steps.push({ ...work, side: 'Right' });
        steps.push({ type: 'rest', round, index, duration: SIDE_REST, switchSide: true });
        steps.push({ ...work, side: 'Left' });
      } else steps.push(work);
    });
  }
  return steps;
}

export function duration(plan, type) {
  return sequence(plan).reduce((sum, s) => sum + (!type || s.type === type ? s.duration : 0), 0);
}

// Calendar dates are local. Use UTC only for arithmetic on date-only strings so
// daylight saving changes cannot shift a scheduled session into another week.
export function localDate(d = new Date()) {
  return [d.getFullYear(), d.getMonth() + 1, d.getDate()]
    .map((n) => String(n).padStart(2, '0'))
    .join('-');
}
export function validDate(value) {
  return (
    /^\d{4}-\d\d-\d\d$/.test(value) && Number.isFinite(Date.parse(value)) && addDays(value, 0) === value
  );
}
export const addDays = (date, n) => new Date(Date.parse(date) + n * 86400000).toISOString().slice(0, 10);
export const weekday = (date) => new Date(date).getUTCDay();
export const daysBetween = (a, b) => (Date.parse(b) - Date.parse(a)) / 86400000;

export function scheduled(start, date) {
  const diff = daysBetween(start, date);
  const days = [1, 2, 4, 5];
  const i = days.indexOf(weekday(date));
  if (diff < 0 || i < 0) return null;
  const first = Math.max(0, days.indexOf(weekday(start)));
  return { week: 1 + (Math.floor(diff / 7) % 6), day: 1 + ((i - first + 4) % 4) };
}
