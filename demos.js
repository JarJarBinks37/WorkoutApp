import { icon } from './ui.js';

// Keys match the movement names after removing the program's (R/L) suffix.
// Each silent loop is a transparent animated WebP with a static reduced-motion pose.
const demos = new Map([
  ['Dead Stop Swings', { loop: 'dead-stop-swings.webp', still: 'swing-still.webp' }],
  ['KB Swings', { loop: 'kb-swings.webp', still: 'swing-still.webp' }],
]);

export function showDemo(container, name, paused = false) {
  const clip = demos.get(name);
  if (!clip) {
    container.replaceChildren();
    return;
  }
  let button = container.querySelector('button');
  if (button?.dataset.exercise !== name) {
    button = document.createElement('button');
    button.className = 'demo';
    button.dataset.exercise = name;
    const image = new Image();
    image.alt = name + ' demonstration';
    image.addEventListener('error', () => button.remove());
    button.append(image);
    button.insertAdjacentHTML('beforeend', icon('play'));
    button.dataset.still = String(matchMedia('(prefers-reduced-motion: reduce)').matches);
    button.addEventListener('click', () => {
      button.dataset.still = String(button.dataset.still !== 'true');
      update(button);
    });
    container.replaceChildren(button);
  }
  button.disabled = paused;
  update(button);

  function update(element) {
    const still = element.disabled || element.dataset.still === 'true';
    const src = 'assets/demos/' + (still ? clip.still : clip.loop);
    const img = element.querySelector('img');
    if (img.getAttribute('src') !== src) img.src = src;
    element.setAttribute('aria-label', (still ? 'Play' : 'Pause') + ' ' + name + ' demo');
    element.classList.toggle('still', still && !element.disabled);
  }
}
