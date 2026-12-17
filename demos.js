import { icon } from './ui.js';

// Keys match the movement names after removing the program's (R/L) suffix.
// Each silent loop is a transparent animated WebP with a static reduced-motion pose.
const demos = new Map([
  ['Cobra into Downward Dog', 'cobra-dog'],
  ['Cobra → Downward Dog', 'cobra-dog'],
  ['Diamond Hand Cobra → Child Pose', 'diamond-child'],
  ['Lunge T-Spine Twist', 'lunge-twist'],
  ['Dead Stop Swings', 'dead-stop-swings'],
  ['Offset Reverse Lunge w/ Knee Drive', 'knee-drive'],
  ['Cross-Load Reverse Lunge Pulses', 'lunge-pulses'],
  ['Offset Push-Ups', 'offset-pushup'],
  ['Leaning Forward Rows', 'forward-row'],
  ['Half Burpees', 'half-burpee'],
  ['KB Swings', 'kb-swings'],
  ['Double Hand Dead Cleans', 'double-hand-dead-clean'],
  ['Goblet Squat to Press', 'goblet-squat-press'],
  ['Rotational Reverse Lunges', 'rotational-reverse-lunge'],
  ['High Plank Leans', 'high-plank-leans'],
  ['Alt Bear Crawl Rows', 'alt-bear-crawl-rows'],
  ['Cross Body Mtn Climbers', 'cross-body-mtn-climbers'],
]);

export function showDemo(container, name, { paused = false, side, movementId } = {}) {
  const clip = movementId || demos.get(name);
  const directory = movementId ? 'assets/practice/' : 'assets/demos/';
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
  // Unilateral clips are rendered on the athlete's right. Mirror the figure only.
  button.dataset.side = side || '';
  button.disabled = paused;
  update(button);

  function update(element) {
    const still = element.disabled || element.dataset.still === 'true';
    const pose = clip === 'dead-stop-swings' || clip === 'kb-swings' ? 'swing' : clip;
    const src = directory + (still ? pose + '-still' : clip) + '.webp';
    const img = element.querySelector('img');
    if (img.getAttribute('src') !== src) img.src = src;
    element.setAttribute('aria-label', (still ? 'Play' : 'Pause') + ' ' + name + ' demo');
    element.classList.toggle('still', still && !element.disabled);
  }
}
