function planner(){
  const dates=[...new Set(state.tasks.map(t=>t.date))];
  const waiting=state.tasks.some(t=>!t.done && t.date<=state.today);
  const generated=state.tasks.some(t=>t.date===state.today);
  const action='<button class="primary" data-act="generate" '+(waiting?'disabled':'')+'>'+(generated?'Generate more plan':'Generate today’s plan')+'</button>';
  return head('Study planner',waiting?'Complete outstanding tasks to unlock the next batch.':'Generate a daily batch based on your priorities and performance.',action)+
    '<div class="stack">'+(dates.length?dates.map(d=>'<section class="card"><div class="section-head"><h2>'+fmtDate(d)+'</h2><span class="badge">'+
      state.tasks.filter(t=>t.date===d).reduce((a,t)=>a+t.minutes,0)+' min</span></div>'+taskRows(state.tasks.filter(t=>t.date===d))+'</section>').join(''):'<section class="card">'+empty('Generate a plan after adding your subjects and topics.')+'</section>')+'</div>';
}
