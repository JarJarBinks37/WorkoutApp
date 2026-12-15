export const main = document.querySelector('main');
export const modal = document.querySelector('dialog');
export const icon = (name) =>
  `<svg class="icon ${name}" aria-hidden="true"><use href="assets/icons.svg#${name}"/></svg>`;
export const control = (action, glyph, text) =>
  `<button data-action="${action}" class="control" aria-label="${text}" title="${text}">${icon(glyph)}</button>`;
export const pad = (n) => String(n).padStart(2, '0');
export const time = (sec) => Math.floor(sec / 60) + ':' + pad(sec % 60);
export const fmt = (date, options = { month: 'short', day: 'numeric' }) =>
  new Date(date).toLocaleDateString('en-US', { timeZone: 'UTC', ...options });
export function dialog(title, html) {
  modal.innerHTML = `<div class="between"><h2 id="dialog-title">${title}</h2>${control('close', 'x', 'Close')}</div>${html}`;
  if (!modal.open) modal.showModal();
  modal.scrollTop = 0;
}
