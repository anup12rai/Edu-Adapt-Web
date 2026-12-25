function focus(){
  return head('Focus timer','Use a focused study session and log your time.')+
    '<div class="grid"><section class="card"><h2>Pomodoro timer</h2><div class="timer" id="timer"></div>'+
    '<div class="actions">'+button(timer.running?'Pause':'Start','timer-toggle')+button('Reset','timer-reset','','secondary')+button('25 min','timer-25','','secondary')+button('5 min','timer-5','','secondary')+'</div></section>'+
    '<section class="card"><h2>Log study time</h2>'+(state.subjects.length?'<form id="session-form" style="margin-top:16px">'+select('Subject','subject_id',subjectOptions())+
      field('Minutes','minutes','number',25,'required min="1" max="720"')+'<button class="primary">Save session</button></form>':empty('Add a subject first.'))+
    '</section></div><section class="card" style="margin-top:18px"><h2>Recent sessions</h2>'+
    (state.sessions.slice(0,20).map(s=>'<div class="row"><span>'+esc(state.subjects.find(x=>x.id===s.subject_id)?.name)+'</span><span class="small">'+s.minutes+' min · '+fmtDate(s.date)+'</span></div>').join('')||empty('No sessions logged yet.'))+'</section>';
}
function updateTimer(){
  const el=document.querySelector('#timer');
  if(el)el.textContent=String(Math.floor(timer.left/60)).padStart(2,'0')+':'+String(timer.left%60).padStart(2,'0');
}
function tick(){
  if(!timer.running)return;
  timer.left=Math.max(0,Math.ceil((timer.end-Date.now())/1000));
  if(!timer.left){timer.running=false;clearInterval(tickHandle);toast('Focus session complete. Log your study time.');render()}
  updateTimer();
}
function toggleTimer(){
  if(timer.running){tick();timer.running=false;clearInterval(tickHandle)}
  else{if(!timer.left)timer.left=1500;timer.end=Date.now()+timer.left*1000;timer.running=true;tickHandle=setInterval(tick,250)}
  render();
}
function resetTimer(seconds){
  clearInterval(tickHandle);timer={left:seconds,running:false,end:0};render();
}
