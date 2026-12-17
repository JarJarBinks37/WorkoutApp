import {
  PROGRAM,
  EXERCISE_CUES,
  EXERCISE_GROUPS,
  EXERCISE_TO_GROUP,
  BODY_ZONE_LABELS,
  getBodyZones,
  localDate,
  addDays,
  scheduled,
  weekday,
  duration,
  parseExercise,
} from './program.js';
import { anchor, history, enabled, toggle, restart } from './storage.js';
import { icon, control, main, modal, dialog, pad, fmt, time } from './ui.js';
import * as timer from './timer.js';
import { showDemo } from './demos.js';
import { bodyAreas, primaryArea, movements } from './catalog.js';

const header = document.querySelector('header');
const tabs = {
  Today: 'house',
  Calendar: 'calendar-days',
  Exercises: 'dumbbell',
  Progress: 'chart-no-axes-column-increasing',
};
const names = Object.keys(EXERCISE_CUES).sort((a, b) => a.localeCompare(b));
const collections = {
  Exercises: names.map((name, index) => ({
    name, index, area: primaryArea[name], group: EXERCISE_TO_GROUP[name],
  })),
  Movements: movements.map((item, index) => ({ ...item, index })),
};
let collection = 'Exercises';
const filters = {
  Exercises: { query: '', category: '' },
  Movements: { query: '', category: '' },
};
const calendarDate = (d) => fmt(d, { weekday: 'long', month: 'long', day: 'numeric' });
const monthTitle = (d) => fmt(d, { month: 'long', year: 'numeric' });
const label = (s) => `Week ${s.week} · Day ${s.day}`;
const planFor = (s) => PROGRAM[s.week][s.day];
const training = (date) => scheduled(start, date);
const monday = (date) => addDays(date, -((weekday(date) + 6) % 7));
const range = (n) => Array.from({ length: n }, (_, i) => i);
const weekDates = (date) => range(7).map((i) => addDays(monday(date), i));

let tab = 'Today',
  today = localDate(),
  selected = today,
  start,
  log,
  viewed;
function sync() {
  today = localDate();
  start = anchor();
  log = history();
}
function go(page, date = localDate()) {
  tab = page;
  selected = date;
  render();
  window.scrollTo(0, 0);
}
function render() {
  sync();
  document.body.className = '';
  header.innerHTML = `<div class="wrap between">
    <button data-tab="Today" class="brand"><img src="assets/mark.svg" alt="">Kettlebell<span>HIIT</span></button>
    <nav>${Object.entries(tabs)
      .map(
        ([name, glyph]) =>
          `<button data-tab="${name}" ${tab === name ? 'aria-current="page"' : ''}>${icon(glyph)}${name}</button>`,
      )
      .join('')}</nav>
    ${control('settings', 'settings', 'Settings')}</div>`;
  main.className = 'wrap';
  main.innerHTML = { Today: dashboard, Calendar: calendar, Exercises: library, Progress: progress }[
    tab
  ]();
  if (tab === 'Exercises') {
    main.querySelector('input').value = filters[collection].query;
    main.querySelector('select').value = filters[collection].category;
    updateResults();
  }
}

function nextWorkout(date) {
  let d = date < start ? start : date;
  while (!training(d)) d = addDays(d, 1);
  return d;
}
function dashboard() {
  viewed = nextWorkout(today);
  const rest = viewed !== today;
  return `<div class="heading between"><h1>${today < start ? 'Upcoming workout' : rest ? 'Rest day' : 'Today’s workout'}</h1>
    <button data-tab="Calendar" class="date">${icon('calendar-days')}${calendarDate(today)}</button></div>
    <div class="dashboard">
      ${hero(viewed, rest)}
      ${thisWeek()}
      ${lineup(viewed)}
      <aside>${preferences()}</aside>
    </div>`;
}

function matchesPlan(date) {
  const plan = training(date);
  return plan && log[date]?.week === plan.week && log[date]?.day === plan.day;
}
function hero(date, upcoming = false) {
  const s = training(date),
    plan = planFor(s);
  const done = matchesPlan(date);
  return `<section class="hero">
    <div class="art"><img src="assets/bell.webp" alt="" fetchpriority="high"></div>
    <div class="kicker">${upcoming ? 'Next · ' + fmt(date) + ' · ' : done ? icon('circle-check') + ' Completed · ' : ''}${label(s)}</div>
    <h2>Full Body HIIT</h2>
    <div class="metrics"><span>${icon('clock-3')}${Math.round(duration(plan) / 60)} min</span>
      <span>${icon('repeat')}${plan.rounds} rounds</span><span>${icon('layers')}${plan.ex.length} exercises</span></div>
    <button class="primary" data-action="start">${icon('play')}${done ? 'Repeat workout' : upcoming ? 'Start early' : 'Start workout'}</button>
  </section>`;
}
function lineup(date) {
  const plan = planFor(training(date));
  return `<section class="panel lineup">
    <div class="between"><h2>Exercise lineup</h2><button class="text" data-action="breakdown">${icon('info')}Workout details</button></div>
    ${plan.ex
      .map(parseExercise)
      .map(
        ({ dur, name, sided }, i) => `
      <button class="row" data-ex="${names.indexOf(name)}"><span class="num">${pad(i + 1)}</span>
        <span class="name">${name}</span><span class="duration">${dur}s${sided ? '<small>per side</small>' : ''}</span>${icon('chevron-right')}</button>`,
      )
      .join('')}
  </section>`;
}
function breakdown() {
  const plan = planFor(training(viewed));
  const zones = getBodyZones(plan);
  dialog(
    'Workout details',
    `<div class="tiles">${stat(time(duration(plan, 'work')), 'Work')}${stat(time(duration(plan, 'rest')), 'Rest')}${stat(time(duration(plan)), 'Total')}</div>
    <p>Start with a 3-second countdown. Repeat the lineup ${plan.rounds} times, resting 30 seconds between exercises and 60 seconds between rounds.</p>
    <p>For two-sided moves, work the full time on the right, rest 30 seconds, then switch to the left.</p>
    <h3>Muscle focus</h3><div class="muscles"><svg viewBox="0 0 360 525" aria-hidden="true">
      ${['body-base', ...zones.map((z) => 'zone-' + z)].map((id) => `<use href="assets/body-map.svg#${id}"/>`).join('')}</svg>
      <div>${zones.map((z) => BODY_ZONE_LABELS[z]).join(' · ')}</div></div>`,
  );
}

function dayButton(date, compact = false) {
  const done = log[date],
    s = training(date);
  const chosen = date === selected;
  return `<button data-date="${date}" class="day ${done ? 'done' : s ? 'scheduled' : ''} ${chosen ? 'chosen' : ''} ${date === today ? 'today' : ''}"
    aria-label="${calendarDate(date)}, ${done ? 'Completed' : s ? label(s) : 'Rest day'}" ${date === today ? 'aria-current="date"' : ''}>
    ${compact ? '<small>' + fmt(date, { weekday: 'short' }) + '</small>' : ''}<span>${Number(date.slice(-2))}</span>
    ${done ? icon('check') : '<i></i>'}</button>`;
}
function thisWeek() {
  const dates = weekDates(today);
  const count = dates.filter(matchesPlan).length;
  const total = dates.filter(training).length;
  return `<section class="panel week">
    <div class="between"><h2>This week</h2><button data-tab="Calendar" class="text">Calendar ${icon('arrow-right')}</button></div>
    <div class="days">${dates.map((d) => dayButton(d, true)).join('')}</div>
    <div class="week-progress">
      <div class="between"><span>Workouts completed</span><b>${count} / ${total}</b></div>
      <progress value="${count}" max="${total || 1}" aria-label="Workouts completed"></progress>
    </div></section>`;
}
const settings = {
  Sound: ['volume-2', 'Sound cues'],
  Vibrate: ['vibrate', 'Vibration'],
  Awake: ['sun', 'Keep screen awake'],
};
function preferences() {
  return `<section class="panel prefs"><h2>Timer settings</h2>
    ${Object.entries(settings)
      .map(
        ([
          key,
          [glyph, title],
        ]) => `<button class="setting" data-option="${key}" role="switch" aria-checked="${enabled(key)}">
      ${icon(glyph)}<span>${title}${(key === 'Vibrate' && !navigator.vibrate) || (key === 'Awake' && !navigator.wakeLock) ? '<small>Unavailable in this browser</small>' : ''}</span><i></i></button>`,
      )
      .join('')}</section>`;
}
function showSettings() {
  dialog(
    'Settings',
    `${preferences()}<p>Switching apps or locking your screen pauses the timer. Screen wake and vibration depend on your device.</p>
    <h3>Six-week program</h3><p>Starts ${fmt(start, { dateStyle: 'medium' })}. Training repeats every six weeks on Monday, Tuesday, Thursday and Friday.</p>
    <button class="text" data-action="notes">${icon('book-open')}Program notes</button>
    <button class="secondary" data-action="restart">${icon('refresh-cw')}Restart program</button>`,
  );
}
function notes() {
  dialog(
    'Program notes',
    `<p>The 24 workouts follow the exercise order, work times and rounds in the program PDF.</p>
    <h3>Week 1 · Day 3</h3><p>Weighted Horse Stance Pulses now last 40 seconds, as printed. The old timer used 45 seconds.</p>
    <h3>Week 5 · Day 2</h3><p>The PDF cuts off the ladder name at “REA…”. This app keeps “Reach” from the original timer.</p>
    <p>The PDF does not specify rests, weekdays, repeats after week six or how to split R/L. The timer keeps the original schedule, 3-second countdown, full intervals per side, 30-second rests and 60-second round breaks.</p>
    <a class="text" href="Workout.pdf" target="_blank" rel="noopener">Open Workout.pdf ${icon('arrow-up-right')}</a>`,
  );
}

function calendar() {
  const first = selected.slice(0, 7) + '-01';
  const lead = (weekday(first) + 6) % 7;
  const length = new Date(Date.UTC(+first.slice(0, 4), +first.slice(5, 7), 0)).getUTCDate();
  const s = training(selected);
  viewed = selected;
  return `<div class="between heading"><h1>Calendar</h1><button class="text" data-action="today">Jump to today</button></div>
    <div class="columns"><section class="panel month">
    <div class="between">${control('prev', 'chevron-left', 'Previous month')}<button class="month-title" data-action="month">${monthTitle(first)}</button>${control('next', 'chevron-right', 'Next month')}</div>
    <div class="days">${weekDates(selected)
      .map((d) => '<small>' + fmt(d, { weekday: 'short' }) + '</small>')
      .join('')}
      ${'<span></span>'.repeat(lead)}${range(length)
        .map((i) => dayButton(addDays(first, i)))
        .join('')}</div>
    <div class="legend"><span><i></i>Training</span><span>${icon('check')}Completed</span><span>Rest</span></div></section>
    <div><h2 class="selected-title">${calendarDate(selected)}</h2>
    ${log[selected] ? '<p class="record">Logged ' + label(log[selected]) + ' · ' + time(loggedTime(log[selected])) + '</p>' : ''}
    ${
      s
        ? hero(selected) + lineup(selected)
        : `<section class="panel empty">${icon('moon')}<h2>${selected < start ? 'Before program start' : 'Rest day'}</h2>
      <button class="text" data-date="${nextWorkout(selected)}">Next workout · ${fmt(nextWorkout(selected))} ${icon('arrow-right')}</button></section>`
    }</div></div>`;
}

function library() {
  const exercises = collection === 'Exercises';
  const search = 'Search ' + collection.toLowerCase();
  const areas = bodyAreas.filter((area) => collections[collection].some((item) => item.area === area));
  return `<div class="heading"><h1>Exercise library</h1></div>
    <div class="collections" role="group" aria-label="Library sections">
      ${Object.entries(collections).map(([title, items]) =>
        `<button data-collection="${title}" aria-pressed="${title === collection}" aria-controls="results">
          ${title}<span aria-hidden="true">${items.length}</span></button>`).join('')}
    </div>
    <div class="tools"><label>${icon('search')}<input type="search" aria-label="${search}" placeholder="${search}"></label>
    <select aria-label="${exercises ? 'Exercise group or body area' : 'Body area'}">
      <option value="">${exercises ? 'All groups and areas' : 'All body areas'}</option>
      ${exercises ? `<optgroup label="Exercise group">${EXERCISE_GROUPS.map((g) => `<option>${g.title}</option>`).join('')}</optgroup>` : ''}
      <optgroup label="Body area">${areas.map((area) => `<option>${area}</option>`).join('')}</optgroup>
    </select></div>
    <section id="results"></section>`;
}
function updateResults() {
  const { query, category } = filters[collection];
  const normalize = (value) => value.toLowerCase().replace(/\bkb\b/g, 'kettlebell').replace(/[^a-z0-9]/g, '');
  const terms = query.trim().split(/\s+/).map(normalize);
  const matches = collections[collection].filter(({ name, area, group, tags }) => {
    if (category && category !== area && category !== group) return false;
    const aliases = name.replace(/\bAlt\b/g, 'Alternating').replace(/H2H/g, 'Hand to Hand').replace(/Mtn/g, 'Mountain');
    const fields = [name, aliases, area, group, tags].filter(Boolean).map(normalize);
    return terms.every((term) => fields.some((field) => field.includes(term)));
  });
  const exercises = collection === 'Exercises';
  const noun = exercises ? 'exercise' : 'movement';
  const description = exercises
    ? 'Exercises from your six-week workout plan'
    : 'Tap a movement for instructions and a demo';
  const status = query.trim() || category
    ? `${matches.length} ${noun}${matches.length === 1 ? '' : 's'}`
    : description;
  document.querySelector('#results').innerHTML =
    `<p role="status">${status}</p>
    <div class="results">${matches.map(({ name, index, group, area }) =>
      `<button class="panel row" data-${exercises ? 'ex' : 'move'}="${index}"><span class="name">${name}<small>${group || area}</small></span>${icon('chevron-right')}</button>`).join('')}</div>
    ${matches.length ? '' : '<button class="text" data-action="clear">Clear filters</button>'}`;
}
function cue(name, side) {
  showInstruction(name, EXERCISE_TO_GROUP[name], EXERCISE_CUES[name], { side });
}
function showInstruction(name, category, instruction, { side, movementId }) {
  dialog(
    name,
    `<p class="accent">${side ? side + ' side · ' : ''}${category}</p><div class="demo-slot"></div><p class="cue">${instruction}</p>
   <button class="primary" data-action="close">${timer.active() ? 'Back to paused workout' : 'Got it'}</button>`,
  );
  showDemo(modal.querySelector('.demo-slot'), name, { side, movementId });
}
modal.addEventListener('close', () => modal.querySelector('.demo-slot')?.replaceChildren());

const stat = (value, title) => `<div><strong>${value}</strong><small>${title}</small></div>`;
function loggedTime(entry) {
  if (Number.isFinite(entry.seconds) && entry.seconds >= 0) return entry.seconds;
  // Legacy totals included three 45s holds in W1D3, now 40s each.
  return duration(planFor(entry)) + (entry.week === 1 && entry.day === 3 ? 15 : 0);
}
function progress() {
  const dates = Object.keys(log).sort().reverse();
  let current = 0,
    best = 0,
    minutes = 0;
  const unique = new Set();
  for (const date of dates) {
    const entry = log[date];
    unique.add(label(entry));
    minutes += loggedTime(entry) / 60;
  }
  for (let d = start; d <= today; d = addDays(d, 1)) {
    if (!training(d)) continue;
    if (matchesPlan(d)) best = Math.max(best, ++current);
    else if (d !== today) current = 0;
  }
  return `<div class="heading between"><h1>Progress</h1><button class="text" data-action="notes">Program notes ${icon('info')}</button></div>
    <div class="columns"><section class="panel stats"><h2>Six-week program</h2>
    <div class="ring" style="--done:${(unique.size / 24) * 360}deg"><div><strong>${Math.round((unique.size / 24) * 100)}%</strong>${unique.size} of 24 workouts</div></div>
    <div class="tiles">${stat(dates.length, 'Training days')}${stat(Math.round(minutes), 'Total minutes')}${stat(current, 'Current streak')}${stat(best, 'Best streak')}</div>
    <p>Each program day counts once across all cycles. Streaks skip rest days and start from your plan’s start date.</p></section>
    <section class="panel history"><h2>Workout history</h2>
    ${
      dates
        .map(
          (d) =>
            `<button class="row" data-date="${d}">${icon('circle-check')}<span class="name">${label(log[d])}<small>${fmt(d, { dateStyle: 'medium' })}</small></span>${time(loggedTime(log[d]))}${icon('chevron-right')}</button>`,
        )
        .join('') ||
      '<div class="empty">' +
        icon('trophy') +
        '<p>Your first completed workout will appear here.</p><button class="text" data-tab="Today">View today’s plan</button></div>'
    }</section></div>`;
}

function startWorkout() {
  modal.close();
  timer.start(viewed, training(viewed));
}
function changeMonth(dir) {
  if ((dir < 0 && selected.startsWith('1000-01')) || (dir > 0 && selected.startsWith('9999-12'))) return;
  const first = selected.slice(0, 7) + '-01';
  const changed = addDays(first, dir > 0 ? 32 : -1);
  go('Calendar', changed.slice(0, 7) + '-01');
}

const actions = {
  settings: showSettings,
  notes,
  breakdown,
  close: () => modal.close(),
  today: () => go('Calendar'),
  prev: () => changeMonth(-1),
  next: () => changeMonth(1),
  month: () =>
    dialog(
      'Jump to month',
      `<input aria-label="Month" type="month" value="${selected.slice(0, 7)}">
    <button class="primary" data-action="jump">Show month</button>`,
    ),
  jump: () => {
    const value = modal.querySelector('input').value;
    if (/^[1-9]\d{3}-(0[1-9]|1[0-2])$/.test(value)) {
      modal.close();
      go('Calendar', value + '-01');
    }
  },
  clear: () => {
    filters[collection] = { query: '', category: '' };
    render();
    main.querySelector('input').focus();
  },
  start: () => {
    if (viewed !== today || log[viewed]) {
      dialog(
        'Start ' + label(training(viewed)) + '?',
        `<p>This workout will be logged for ${fmt(viewed, { dateStyle: 'full' })}.${log[viewed] ? ' Completing it again updates that day’s entry.' : ''}</p>
        <button class="primary" data-action="confirm-start">Start workout</button><button class="secondary" data-action="close">Cancel</button>`,
      );
    } else startWorkout();
  },
  'confirm-start': startWorkout,
  restart: () => {
    const date = nextTrainingDay();
    dialog(
      'Restart six-week program?',
      `<p>Week 1, Day 1 will start on ${fmt(date, { dateStyle: 'full' })}. This changes the schedule and restarts your streak calculation. Your workout history and timer settings will stay saved.</p>
      <button class="primary danger" data-action="confirm-restart">Restart schedule</button>
      <button class="secondary" data-action="close">Cancel</button>`,
    );
  },
  'confirm-restart': () => {
    restart(nextTrainingDay());
    modal.close();
    go('Today');
  },
};
function nextTrainingDay() {
  let date = localDate();
  while (![1, 2, 4, 5].includes(weekday(date))) date = addDays(date, 1);
  return date;
}

document.addEventListener('click', (e) => {
  const button = e.target.closest('button');
  if (!button) return;
  const { tab: page, date, option, action, ex, move, collection: section } = button.dataset;
  if (page) go(page);
  else if (date) {
    go('Calendar', date);
    if (matchMedia('(max-width:920px)').matches) {
      const end = main.querySelector('.hero, .empty').getBoundingClientRect().bottom;
      window.scrollBy(
        0,
        Math.max(0, end - document.querySelector('nav').getBoundingClientRect().top + 16),
      );
    }
  } else if (option) {
    toggle(option);
    document
      .querySelectorAll('[data-option="' + option + '"]')
      .forEach((el) => el.setAttribute('aria-checked', enabled(option)));
  } else if (section) {
    collection = section;
    render();
    main.querySelector('[aria-pressed="true"]').focus({ preventScroll: true });
  } else if (ex !== undefined) cue(names[+ex]);
  else if (move !== undefined) {
    const item = movements[+move];
    showInstruction(item.name, item.area, item.cue, { movementId: item.id });
  } else if (actions[action]) actions[action]();
  else timer.handle(action);
});
main.addEventListener('input', (e) => {
  if (tab !== 'Exercises') return;
  if (e.target.matches('input')) filters[collection].query = e.target.value;
  if (e.target.matches('select')) filters[collection].category = e.target.value;
  updateResults();
});
modal.addEventListener('click', (e) => {
  if (e.target === modal) {
    const r = modal.getBoundingClientRect();
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom)
      modal.close();
  }
});
function refresh() {
  if (document.body.classList.contains('training') || modal.open) return;
  if (tab === 'Today') selected = localDate();
  render();
}
window.addEventListener('storage', refresh);
document.addEventListener('visibilitychange', () => {
  if (!document.hidden && today !== localDate()) refresh();
});
setInterval(() => {
  if (today !== localDate()) refresh();
}, 30000);
sync();
if (!timer.init(() => go('Today'), cue)) render();
