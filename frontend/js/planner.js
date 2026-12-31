// A finished block belongs to the day it was completed, an unfinished one to the day it was planned.
function taskDay(task){return task.done?(task.completed_on||task.date):task.date}
function overdueTasks(){return app.data.tasks.filter(t=>!t.done&&t.date<app.data.today)}
// Unfinished blocks first, so a new plan is visible without scrolling.
function todayTasks(){return app.data.tasks.filter(t=>taskDay(t)===app.data.today).sort((a,b)=>a.done-b.done)}
function plannerCard(title,tasks,badge,message){
  return '<section class="card"><div class="section-head"><h2>'+e(title)+'</h2>'+badge+'</div>'+
    (tasks.length?taskList(tasks):empty(message))+'</section>';
}
function plannerToday(){
  const d=app.data, date=new Date(d.today+'T12:00:00');
  date.setDate(date.getDate()-1);
  const yesterday=dateKey(date);
  const tasks=todayTasks(), overdue=overdueTasks();
  const dates=[...new Set(overdue.map(t=>t.date))].sort().reverse();
  const done=tasks.filter(t=>t.done).length;
  return plannerCard('Today · '+formatDate(d.today),tasks,tasks.length?'<span class="badge">'+done+' of '+tasks.length+' done</span>':'',
      overdue.length?'Complete the earlier blocks below to unlock today’s plan.':'No blocks for today yet. Generate a plan to start.')+
    dates.map(day=>plannerCard((day===yesterday?'Yesterday · ':'')+formatDate(day),overdue.filter(t=>t.date===day),
      '<span class="badge Medium">Overdue</span>')).join('');
}
function plannerHistory(){
  const tasks=app.data.tasks, dates=[...new Set(tasks.map(taskDay))].sort().reverse();
  return dates.map(day=>plannerCard(formatDate(day),tasks.filter(t=>taskDay(t)===day),'')).join('')||
    plannerCard('History',[],'','Your study blocks will appear here after you generate a plan.');
}
function plannerView(){
  const d=app.data, blocked=d.tasks.some(t=>!t.done&&t.date<=d.today);
  const generated=d.tasks.some(t=>t.date===d.today), history=app.plannerTab==='history';
  const tab=(id,label,selected)=>'<button type="button" class="tab" data-action="planner_tab" data-id="'+id+'" aria-pressed="'+selected+'">'+label+'</button>';
  return heading('Study planner',blocked?'Complete outstanding blocks to unlock the next plan.':'Generate a plan based on your priorities and recent study performance.',
    '<button class="btn" data-action="generate" '+(blocked?'disabled':'')+'>'+(generated?'Generate more plan':'Generate today’s plan')+'</button>')+
    '<div class="tabs" role="group" aria-label="Planner view">'+tab('today','Today',!history)+tab('history','History',history)+'</div>'+
    '<div class="stack">'+(history?plannerHistory():plannerToday())+'</div>';
}
