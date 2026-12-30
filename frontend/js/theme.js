// Loaded in <head> without defer so the saved theme applies before the first paint.
const themeKey='eduadapt-theme';
const systemDark=window.matchMedia('(prefers-color-scheme: dark)');
let themeChoice='system';
function applyTheme(choice){
  themeChoice=['light','dark'].includes(choice)?choice:'system';
  const dark=themeChoice==='dark'||(themeChoice==='system'&&systemDark.matches);
  document.documentElement.dataset.theme=dark?'dark':'light';
}
function saveTheme(choice){
  applyTheme(choice);
  try{localStorage.setItem(themeKey,themeChoice)}catch(_){/* Storage is blocked: the theme lasts for this page only. */}
}
try{applyTheme(localStorage.getItem(themeKey))}catch(_){applyTheme('system')}
systemDark.addEventListener('change',()=>applyTheme(themeChoice));
// Keep other open tabs in step.
window.addEventListener('storage',event=>{
  if(event.key!==themeKey)return;
  applyTheme(event.newValue);
  const option=document.querySelector('input[name="theme"][value="'+themeChoice+'"]');
  if(option)option.checked=true;
});
