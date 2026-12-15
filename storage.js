import { validDate, PROGRAM } from './program.js';

const defaults = { hiitProgramStart: '2026-07-27', hiitScheduleVersion: '6', hiitProgress: '{}' };
const fallback = new Map();
let corrupt = false;

function warn(message) {
  const banner = document.querySelector('#warning');
  banner.hidden = false;
  banner.textContent = message;
}

function read(key) {
  if (fallback.has(key)) return fallback.get(key);
  try {
    return localStorage.getItem(key) ?? defaults[key];
  } catch {
    warn('Browser storage is unavailable. Changes will only last until you reload.');
    return defaults[key];
  }
}

function write(key, value) {
  try {
    localStorage.setItem(key, value);
    fallback.delete(key);
    return true;
  } catch {
    fallback.set(key, value);
    warn('Could not save to this browser. Changes will only last until you reload.');
    return false;
  }
}

// Never replace a stored anchor on a version change, even for pre-v6 browsers.
export function anchor() {
  const date = read('hiitProgramStart');
  return validDate(date) ? date : defaults.hiitProgramStart;
}
export function restart(date) {
  if (write('hiitProgramStart', date)) write('hiitScheduleVersion', '6');
}
export const enabled = (name) => read('hiit' + name + 'On') !== 'false';
export const toggle = (name) => write('hiit' + name + 'On', String(!enabled(name)));

function record() {
  try {
    const data = JSON.parse(read('hiitProgress'));
    if (data && typeof data === 'object' && !Array.isArray(data)) return data;
  } catch {
    /* Leave unreadable data intact. */
  }
  corrupt = true;
  warn('Saved history could not be read. It has been left untouched. New completions cannot be saved.');
  return {};
}
export function history() {
  return Object.fromEntries(
    Object.entries(record()).filter(
      ([date, item]) =>
        validDate(date) &&
        Number.isInteger(item?.week) &&
        Number.isInteger(item.day) &&
        PROGRAM[item.week]?.[item.day],
    ),
  );
}
export function complete(date, week, day, seconds) {
  const data = record();
  if (corrupt) return false;
  data[date] = { week, day, at: Date.now(), seconds };
  return write('hiitProgress', JSON.stringify(data));
}
