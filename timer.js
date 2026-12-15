import { showDemo } from './demos.js';
import { PROGRAM, sequence, validDate } from './program.js';
import { enabled, toggle, complete } from './storage.js';
import { icon, control, main, modal, dialog, time, fmt } from './ui.js';

let session, home, showCue, context, lock, pendingLock, loop;
const key = 'hiitActiveSession';
export const active = () => !!session;
const step = () => session.steps[session.pos];

function audio() {
  try {
    const Audio = window.AudioContext || window.webkitAudioContext;
    if (!Audio || !enabled('Sound')) return;
    context ??= new Audio();
    if (context.state !== 'running') context.resume().catch(() => {});
  } catch {
    /* Continue with visual cues. */
  }
}
function signal(kind) {
  const tick = kind === 'tick';
  if (enabled('Vibrate')) navigator.vibrate?.(tick ? 40 : [70, 40, 70]);
  if (!enabled('Sound') || context?.state !== 'running') return;
  const notes = { tick: [880], work: [1100, 1500], rest: [720, 520], done: [880, 1100, 1500] }[kind];
  notes.forEach((frequency, i) => {
    const tone = context.createOscillator(),
      gain = context.createGain(),
      at = context.currentTime + i * 0.13;
    tone.frequency.value = frequency;
    gain.gain.setValueAtTime(0.34, at);
    gain.gain.exponentialRampToValueAtTime(0.0001, at + (tick ? 0.13 : 0.28));
    tone.connect(gain).connect(context.destination);
    tone.start(at);
    tone.stop(at + 0.3);
  });
}
function release() {
  lock?.release().catch(() => {});
  lock = null;
}
async function keepAwake() {
  if (!navigator.wakeLock || lock || pendingLock || !enabled('Awake') || document.hidden) return;
  pendingLock = true;
  try {
    const sentinel = await navigator.wakeLock.request('screen');
    if (!session || session.paused || document.hidden) {
      await sentinel.release();
      return;
    }
    lock = sentinel;
    lock.addEventListener('release', () => {
      if (lock === sentinel) lock = null;
    });
  } catch {
    /* Low power mode or permissions may prevent a wake lock. */
  } finally {
    pendingLock = false;
  }
}

// Only restore on this tab. Do not depend on a callback running while iOS is suspended.
function checkpoint() {
  try {
    if (!session) return sessionStorage.removeItem(key);
    const { date, week, day, pos, remaining, elapsed } = session;
    sessionStorage.setItem(key, JSON.stringify({ date, week, day, pos, remaining, elapsed }));
  } catch {
    /* Session recovery is optional when storage is restricted. */
  }
}
export function init(onHome, onCue) {
  home = onHome;
  showCue = onCue;
  let saved;
  try {
    saved = JSON.parse(sessionStorage.getItem(key));
  } catch {
    return false;
  }
  if (
    !saved ||
    !validDate(saved.date) ||
    !Number.isInteger(saved.week) ||
    !Number.isInteger(saved.day) ||
    !PROGRAM[saved.week]?.[saved.day] ||
    !Number.isInteger(saved.pos) ||
    !Number.isFinite(saved.elapsed) ||
    saved.elapsed < 0 ||
    !Number.isFinite(saved.remaining)
  )
    return false;
  const steps = sequence(PROGRAM[saved.week][saved.day]);
  if (!steps[saved.pos] || saved.remaining <= 0 || saved.remaining > steps[saved.pos].duration * 1000)
    return false;
  session = { ...saved, steps, paused: true };
  mount();
  return true;
}

export function start(date, { week, day }) {
  const steps = sequence(PROGRAM[week][day]);
  session = {
    date,
    week,
    day,
    steps,
    pos: 0,
    remaining: steps[0].duration * 1000,
    elapsed: 0,
    paused: false,
  };
  audio();
  keepAwake();
  mount();
}
function mount() {
  document.body.className = 'training';
  main.className = 'timer';
  main.innerHTML = `<div class="timer-head between">${control('exit', 'x', 'End workout')}<b></b><div id="sound"></div></div>
    <div class="track"></div>
    <section class="stage"><div class="phase"></div><h1 aria-live="polite"></h1>
      <div class="clock" role="timer"></div>
    </section>
    <div class="demo-slot"></div>
    <div class="up-next" aria-live="polite"></div>
    <div class="controls">${control('back', 'skip-back', 'Previous interval')}<button class="primary" data-action="pause"></button>
    ${control('forward', 'skip-forward', 'Next interval')}</div>`;
  window.scrollTo(0, 0);
  paint();
  if (!session.paused) run();
}
function cueButton(name) {
  return `<button class="cue-link" data-action="cue" aria-label="${name} form cue"><span>${name}${icon('info')}</span></button>`;
}
function paint() {
  const s = step(),
    { paused, steps, pos, week, day } = session,
    plan = PROGRAM[week][day];
  const work = s.type === 'work';
  const next = steps[pos + 1];
  const title = work
    ? s.name
    : s.type === 'ready'
      ? 'Get ready'
      : s.roundRest
        ? 'Round rest'
        : s.switchSide
          ? 'Switch sides'
          : 'Rest';
  main.dataset.state = paused ? 'paused' : s.type;
  main.querySelector('.timer-head b').textContent =
    `Round ${s.round} of ${plan.rounds} · ${s.index + 1} / ${plan.ex.length}`;
  main.querySelector('#sound').innerHTML = control(
    'sound',
    enabled('Sound') ? 'volume-2' : 'volume-x',
    enabled('Sound') ? 'Mute sound' : 'Enable sound',
  );
  main.querySelector('.track').innerHTML = plan.ex
    .map((_, i) => `<i class="${i < s.index ? 'past' : i === s.index ? 'now' : ''}"></i>`)
    .join('');
  main.querySelector('.phase').textContent =
    (paused ? 'Paused · ' : '') +
    (work
      ? 'Work' + (s.side ? ' · ' + s.side + ' side' : '')
      : s.type === 'ready'
        ? 'Countdown'
        : 'Recovery');
  const heading = main.querySelector('h1');
  const upcoming = main.querySelector('.up-next');
  upcoming.hidden = work;
  if (work) {
    heading.innerHTML = cueButton(title);
    upcoming.replaceChildren();
  } else {
    heading.textContent = title;
    const label = s.type === 'ready' ? 'First exercise' : 'Up next';
    upcoming.innerHTML = `<small>${label}${next.side ? ' · ' + next.side + ' side' : ''} · ${next.duration}s</small>
      <b>${cueButton(next.name)}</b>`;
  }
  showDemo(main.querySelector('.demo-slot'), s.name, { paused, side: s.side });
  main.querySelector('[data-action=pause]').innerHTML = paused
    ? icon('play') + 'Resume'
    : icon('pause') + 'Pause';
  main.querySelector('[data-action=back]').disabled = pos === 0;
  const forward = main.querySelector('[data-action=forward]');
  forward.setAttribute('aria-label', pos === steps.length - 1 ? 'Finish workout' : 'Next interval');
  forward.title = forward.getAttribute('aria-label');
  forward.innerHTML = icon(pos === steps.length - 1 ? 'check' : 'skip-forward');
  session.shown = null;
  display();
}
function display() {
  const n = Math.ceil(session.remaining / 1000);
  if (session.shown === n) return;
  session.shown = n;
  main.querySelector('.clock').textContent = time(n);
  checkpoint();
  if (n <= 3 && !session.paused) signal('tick');
}
function run() {
  session.last = performance.now();
  loop = setInterval(tick, 100);
}
function tick() {
  if (!session || session.paused) return;
  const now = performance.now(),
    delta = now - session.last;
  // A frozen page can miss visibilitychange. Preserve the last good time.
  if (delta > 4000 || document.hidden) return pause();
  session.last = now;
  session.elapsed += delta;
  session.remaining -= delta;
  if (session.remaining <= 0) {
    if (session.pos === session.steps.length - 1) return finish();
    move(1, session.remaining); // Carry callback lateness through the boundary.
  } else display();
}
function move(dir, offset = 0) {
  session.pos += dir;
  session.remaining = step().duration * 1000 + offset;
  session.last = performance.now();
  paint();
  if (!session.paused && step().type !== 'ready') signal(step().type);
}
function pause() {
  clearInterval(loop);
  release();
  session.paused = true;
  paint();
}
function stop() {
  clearInterval(loop);
  release();
  session = null;
  checkpoint();
}
function finish() {
  const { date, week, day, elapsed } = session;
  const seconds = Math.round(elapsed / 1000);
  const saved = complete(date, week, day, seconds);
  signal('done');
  stop();
  modal.close();
  main.className = 'summary';
  main.innerHTML = `<div class="panel"><div class="medal">${icon('trophy')}</div>
    <h1>Workout complete</h1><p>Week ${week} · Day ${day}</p>
    <strong>${time(seconds)}</strong><small>Time in session</small>
    <p>${saved ? 'Saved for ' + fmt(date, { dateStyle: 'medium' }) : 'Could not save your workout.'}</p>
    <button class="primary" data-action="home">Back to today ${icon('arrow-right')}</button></div>`;
}
export function handle(action) {
  if (action === 'home') return home();
  if (!session) return;
  switch (action) {
    case 'pause':
      if (!session.paused) return pause();
      session.paused = false;
      audio();
      keepAwake();
      paint();
      run();
      break;
    case 'sound':
      toggle('Sound');
      audio();
      paint();
      break;
    case 'back':
      if (session.pos > 0) move(-1);
      break;
    case 'forward':
      if (session.pos + 1 < session.steps.length) return move(1);
      pause();
      dialog(
        'Finish workout?',
        `<p>End this interval early and mark the workout complete?</p>
        <button class="primary" data-action="finish">Finish and save</button><button class="secondary" data-action="close">Cancel</button>`,
      );
      break;
    case 'finish':
      finish();
      break;
    case 'cue': {
      pause();
      const exercise = step().type === 'work' ? step() : session.steps[session.pos + 1];
      showCue(exercise.name, exercise.side);
      break;
    }
    case 'exit':
      pause();
      dialog(
        'End workout?',
        `<p>This unfinished session will be discarded. Your previous workouts will stay saved.</p>
        <button class="primary danger" data-action="discard">Discard session</button><button class="secondary" data-action="close">Keep workout</button>`,
      );
      break;
    case 'discard':
      modal.close();
      stop();
      home();
      break;
  }
}
function suspend() {
  if (session && !session.paused) pause();
}
document.addEventListener('freeze', suspend);
document.addEventListener('visibilitychange', () => {
  if (document.hidden) suspend();
});
window.addEventListener('pagehide', suspend);
