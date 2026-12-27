function reminderList(items){
  return items.length?items.map(n=>'<div class="row"><span>'+e(n.message)+'</span><span class="badge High">'+
    formatDate(n.deadline)+'</span></div>').join(''):empty('No upcoming deadline reminders.');
}
