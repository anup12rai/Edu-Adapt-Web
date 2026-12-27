const focusTimer={seconds:1500,running:false,end:0,interval:null};
function focusView(){
  const d=app.data;
  return heading('Focus timer','Time a study session and log it to a subject.')+
    '<div class="grid"><section class="card"><h2>Pomodoro</h2><div class="timer" id="timer">'+timerText()+'</div><div class="actions">'+
    btn(focusTimer.running?'Pause':'Start','timer_toggle')+btn('25 min','timer25','','secondary')+
    btn('5 min','timer5','','secondary')+'</div></section><section class="card"><h2>Log study time</h2>'+
    (d.subjects.length?'<form data-submit="session" style="margin-top:14px">'+selectField('Subject','subject_id',subjectChoices())+
      field('Minutes','minutes','number',25,'required min="1" max="720"')+'<button class="btn">Save session</button></form>':empty('Add a subject first.'))+
    '</section></div><section class="card" style="margin-top:18px"><h2>Recent sessions</h2>'+
    (d.sessions.map(s=>'<div class="row"><b>'+e(d.subjects.find(x=>x.id===s.subject_id)?.name||'Subject')+'</b><span class="small">'+
      s.minutes+' min · '+formatDate(s.date)+'</span></div>').join('')||empty('No sessions logged.'))+'</section>';
}
function timerText(){return String(Math.floor(focusTimer.seconds/60)).padStart(2,'0')+':'+String(focusTimer.seconds%60).padStart(2,'0')}
function tickFocus(){
  if(!focusTimer.running)return;
  focusTimer.seconds=Math.max(0,Math.ceil((focusTimer.end-Date.now())/1000));
  const el=document.querySelector('#timer');if(el)el.textContent=timerText();
  if(!focusTimer.seconds){clearInterval(focusTimer.interval);focusTimer.running=false;render();notify('Session complete. Log your study time.')}
}
function toggleFocus(){
  if(focusTimer.running){tickFocus();focusTimer.running=false;clearInterval(focusTimer.interval)}
  else{if(!focusTimer.seconds)focusTimer.seconds=1500;focusTimer.end=Date.now()+focusTimer.seconds*1000;
    focusTimer.running=true;focusTimer.interval=setInterval(tickFocus,250)}
  render();
}
function resetFocus(seconds){clearInterval(focusTimer.interval);focusTimer.running=false;focusTimer.seconds=seconds;render()}
