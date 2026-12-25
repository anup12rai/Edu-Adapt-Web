function dashboard(){
  const completed=state.topics.filter(t=>t.done).length;
  const minutes=state.sessions.reduce((a,s)=>a+s.minutes,0);
  const today=state.tasks.filter(t=>t.date===state.today);
  const alerts=state.notifications||[];
  const stats=[['subjects',state.subjects.length,'Subjects'],['check',completed+'/'+state.topics.length,'Topics completed'],
    ['clock',Math.round(minutes/60*10)/10+' h','Focus time'],['target',today.filter(t=>t.done).length+'/'+today.length,'Today’s tasks']];
  return '<section class="hero"><div class="hero-content"><div class="eyebrow">Your study overview</div><h1>Welcome, '+esc(state.user.name.split(' ')[0])+'</h1>'+
    '<p>Plan your study time around your priorities and track your progress.</p>'+
    button('Open planner','go-planner','','light')+'</div><div class="hero-art" aria-hidden="true"><div class="orbit"></div><div class="orbit two"></div><div class="book"></div><span class="spark">✦</span></div></section>'+
    '<div class="stats">'+stats.map(([i,n,t])=>'<div class="stat"><div class="stat-icon">'+icon(i)+'</div><strong>'+n+'</strong><span>'+t+'</span></div>').join('')+'</div>'+
    '<div class="grid"><section class="card"><div class="section-head"><h2>Today’s plan</h2>'+button('View planner','go-planner','','link')+'</div>'+
    taskRows(today)+'</section><section class="card"><div class="section-head"><h2>Subject progress</h2>'+button('Analytics','go-analytics','','link')+'</div>'+
    progressRows()+'</section></div><section class="card" style="margin-top:18px"><h2>Notifications</h2>'+
    (alerts.map(s=>'<div class="row"><span>'+esc(s.message)+'</span><span class="badge High">Due '+fmtDate(s.deadline)+'</span></div>').join('')||
      empty('No unfinished subjects with deadlines in the next 7 days.'))+'</section>';
}
function taskRows(list){
  return list.length?list.map(t=>'<div class="row"><div><div class="row-title">'+esc(t.topic)+'</div><div class="small">'+esc(t.subject)+' · '+t.minutes+' min · '+fmtDate(t.date)+'</div></div>'+
    (t.done?'<span class="badge Low">Done</span>':button('Complete','task-done',t.id,'secondary'))+'</div>').join(''):empty('No scheduled tasks yet. Add topics and generate a study plan.');
}
function progressRows(){
  return state.analysis.length?state.analysis.map(a=>'<div class="row"><div style="flex:1"><div class="row-title">'+esc(a.name)+'</div>'+progress(a.percent)+'</div><span class="small">'+a.percent+'%</span></div>').join(''):empty('Add a subject to see your progress.');
}
