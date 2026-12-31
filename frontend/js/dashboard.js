function dashboardView(){
  const d=app.data, done=d.topics.filter(t=>t.done).length;
  const minutes=d.sessions.reduce((n,s)=>n+s.minutes,0);
  // Unfinished blocks from earlier days are still part of today's work.
  const tasks=[...overdueTasks(),...todayTasks()];
  const stats=[['subjects',d.subjects.length,'Subjects'],['planner',done+'/'+d.topics.length,'Topics complete'],
    ['clock',(minutes/60).toFixed(1)+' h','Focus time'],['calendar',tasks.filter(t=>t.done).length+'/'+tasks.length,'Today’s blocks']];
  return '<section class="hero"><div><div class="eyebrow">Study overview</div><h1>Hello, '+e(d.user.name.split(' ')[0])+'</h1>'+
    '<p>Plan your next study block and keep your semester on track.</p>'+link('Open planner','planner')+'</div></section>'+
    '<div class="stats">'+stats.map(([i,n,t])=>'<div class="stat">'+icon(i)+'<strong>'+e(n)+'</strong><span class="small">'+t+'</span></div>').join('')+'</div>'+
    '<div class="grid"><section class="card"><div class="section-head"><h2>Today’s plan</h2><a href="planner.html">Planner</a></div>'+
      '<div class="task-scroll"'+(tasks.length>8?' tabindex="0" role="region" aria-label="Today’s plan"':'')+'>'+taskList(tasks)+'</div></section>'+
    '<section class="card"><h2>Subject progress</h2>'+progressList(d.analysis)+'</section></div>'+
    '<section class="card" style="margin-top:18px"><h2>Reminders</h2>'+
    reminderList(d.notifications)+'</section>';
}
