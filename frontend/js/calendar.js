function calendar(){
  if(!state.calendarEvents && !state.calendarLoading){
    state.calendarLoading=true;
    api('calendar',{days:30}).then(r=>{state.calendarEvents=r.events;state.calendarLoading=false;if(page==='Calendar')render()})
      .catch(e=>{state.calendarLoading=false;toast(e.message)});
  }
  const eventsList=state.calendarEvents||[];
  const y=month.getFullYear(),m=month.getMonth(),first=new Date(y,m,1),count=new Date(y,m+1,0).getDate();
  let cells=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'].map(d=>'<div class="weekday">'+d+'</div>').join('');
  for(let i=0;i<(first.getDay()+6)%7;i++)cells+='<div></div>';
  for(let i=1;i<=count;i++){
    const key=dateKey(new Date(y,m,i));
    const events=eventsList.filter(t=>t.date===key);
    const deadlines=state.subjects.filter(s=>s.deadline===key);
    cells+='<div class="day '+(key===state.today?'today':'')+'"><b>'+i+'</b>'+
      events.map(t=>'<div class="event">'+esc(t.topic)+(t.done?' ✓':'')+'</div>').join('')+
      deadlines.map(s=>'<div class="event">Due: '+esc(s.name)+'</div>').join('')+'</div>';
  }
  return head('Calendar','Study tasks and subject deadlines.',button('Download 1 week PDF','pdf-week','','secondary')+
    button('Download 1 month PDF','pdf-month'))+'<section class="card"><div class="section-head"><h2>'+
    first.toLocaleDateString(undefined,{month:'long',year:'numeric'})+'</h2><div class="actions">'+button('‹','prev-month','','secondary')+
    button('Today','this-month','','secondary')+button('›','next-month','','secondary')+'</div></div><div class="calendar">'+cells+'</div></section>';
}
