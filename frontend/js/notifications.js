function reminderList(items){
  const overdue=overdueTasks().length;
  const rows=items.map(n=>'<div class="row"><span>'+e(n.message)+'</span><span class="badge High">'+formatDate(n.deadline)+'</span></div>');
  if(overdue)rows.unshift('<div class="row"><span>'+overdue+' unfinished '+(overdue===1?'block':'blocks')+' from earlier days. Complete '+
    (overdue===1?'it':'them')+' to unlock a new plan.</span><span class="badge Medium">Overdue</span></div>');
  if(!items.length)rows.push(app.data.subjects.some(s=>s.deadline)?empty('No unfinished subjects are due in the next 7 days.'):
    '<p class="empty">No deadlines set. Add one to a subject in <a href="subjects.html">Subjects</a> to be reminded 7 days before it.</p>');
  return rows.join('');
}
