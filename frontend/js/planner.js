function plannerView(){
  const d=app.data, blocked=d.tasks.some(t=>!t.done&&t.date<=d.today);
  const generated=d.tasks.some(t=>t.date===d.today);
  const dates=[...new Set(d.tasks.map(t=>t.date))];
  return heading('Study planner',blocked?'Complete outstanding blocks to unlock the next plan.':'Generate a plan based on your priorities and recent study performance.',
    '<button class="btn" data-action="generate" '+(blocked?'disabled':'')+'>'+(generated?'Generate more plan':'Generate today’s plan')+'</button>')+
    '<div class="stack">'+(dates.map(date=>'<section class="card"><h2>'+formatDate(date)+'</h2>'+taskList(d.tasks.filter(t=>t.date===date))+'</section>').join('')||
      '<section class="card">'+empty('Generate your first plan after adding topics.')+'</section>')+'</div>';
}
