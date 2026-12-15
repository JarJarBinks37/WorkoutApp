import assert from 'node:assert/strict';
import {
  PROGRAM,
  EXERCISE_CUES,
  EXERCISE_TO_GROUP,
  parseExercise,
  sequence,
  scheduled,
  addDays,
} from '../program.js';

const anchor = '2026-07-27';
assert.equal(scheduled(anchor, '2026-07-24'), null);
assert.deepEqual(scheduled(anchor, addDays(anchor, 42)), { week: 1, day: 1 });
assert.deepEqual(scheduled('2026-07-28', '2026-08-03'), { week: 1, day: 4 });
assert.deepEqual(scheduled('2026-10-29', '2026-11-05'), { week: 2, day: 1 });
for (let i = 0; i < 42; i++) {
  const slot = [1, 2, 0, 3, 4, 0, 0][i % 7];
  const week = Math.floor(i / 7) + 1;
  const date = addDays(anchor, i);
  assert.deepEqual(scheduled(anchor, date), slot ? { week, day: slot } : null);
  if (!slot) continue;
  const plan = PROGRAM[week][slot];
  const steps = sequence(plan);
  assert.equal(steps[0].duration, 3);
  assert.equal(steps[0].type, 'ready');
  let at = 1;
  for (let round = 1; round <= plan.rounds; round++) {
    for (const [index, ex] of plan.ex.entries()) {
      const { name, dur, sided } = parseExercise(ex);
      assert.ok(EXERCISE_CUES[name] && EXERCISE_TO_GROUP[name]);
      for (const side of sided ? ['Right', 'Left'] : [undefined]) {
        if (at > 1) {
          const rest = steps[at++];
          assert.equal(rest.type, 'rest');
          assert.equal(rest.duration, index === 0 && side !== 'Left' ? 60 : 30);
        }
        const step = steps[at++];
        assert.deepEqual(
          [step.type, step.name, step.duration, step.side, step.round, step.index],
          ['work', name, dur, side, round, index],
        );
      }
    }
  }
  assert.equal(steps.length, at);
}
console.log('All 24 interval sequences and six-week calendar passed.');
