// Original workout clips from WorkoutApp ae98697, keyed by exact program name.
const workoutClips = new Map([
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
]);

// Load only the selected demonstration. A still replaces the animated WebP
// when requested, so reduced-motion users never see a first-frame flash.
function mountFigure(wrap, item, workout=false, side=null){
  const directory = workout ? 'assets/demos/' : 'assets/practice/';
  const still = workout && item.id.endsWith('swings') ? 'swing' : item.id;
  wrap.className='info-anim-wrap practice';
  wrap.innerHTML='<button class="figure-btn"><img alt=""><span></span></button>';
  const button=wrap.firstChild, picture=button.firstChild;
  picture.alt=item.name+' demonstration';
  if(side==='LEFT') picture.style.transform='scaleX(-1)';
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  let playing=!reduced.matches;
  function refresh(){
    picture.src=directory+(playing ? item.id : still+'-still')+'.webp';
    button.lastChild.textContent=playing?'Pause demonstration':'Play demonstration';
  }
  button.onclick=()=>{playing=!playing;refresh()};
  picture.onerror=()=>{wrap.hidden=true};
  function preference(){playing=!reduced.matches;refresh()}
  reduced.addEventListener('change',preference);
  refresh();
  return ()=>{
    reduced.removeEventListener('change',preference);
    picture.onerror=null;
    wrap.hidden=false;
    wrap.replaceChildren();
  };
}
