function calendarView(){
  const days=app.calendarDays, events=app.events || [];
  const start=new Date(app.data.today+'T12:00:00');
  const cells=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'].map(d=>'<div class="weekday">'+d+'</div>').join('');
  let grid=cells+'<div></div>'.repeat((start.getDay()+6)%7);
  for(let i=0;i<days;i++){
    const day=new Date(start);day.setDate(start.getDate()+i);
    const key=dateKey(day);
    grid+='<div class="day '+(i===0?'today':'')+'"><b>'+day.getDate()+' '+day.toLocaleDateString(undefined,{month:'short'})+'</b>'+
      events.filter(t=>t.date===key).map(t=>'<div class="event">'+e(t.topic)+' · '+t.minutes+'m'+(t.done?' ✓':'')+'</div>').join('')+
      app.data.subjects.filter(s=>s.deadline===key).map(s=>'<div class="event">Due: '+e(s.name)+'</div>').join('')+'</div>';
  }
  return heading('Study calendar','Generated tasks and projected study blocks from today.',
    btn('Download 1 week PDF','pdf7','','secondary')+btn('Download 1 month PDF','pdf30'))+
    '<section class="card"><div class="section-head"><h2>Next '+days+' days</h2><div class="actions">'+
    btn('Week','calendar7','','secondary')+btn('Month','calendar30','','secondary')+'</div></div>'+
    (app.calendarLoading?empty('Loading study blocks…'):'<div class="calendar">'+grid+'</div>')+'</section>';
}
async function loadCalendar(){
  const result=await request('calendar',{days:app.calendarDays});
  app.events=result.events;
}
async function downloadPdf(days){
  const result=await request('pdf',{days});
  const bytes=Uint8Array.from(atob(result.pdf),c=>c.charCodeAt(0));
  const url=URL.createObjectURL(new Blob([bytes],{type:'application/pdf'}));
  const a=document.createElement('a');a.href=url;a.download=result.filename;
  document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
}
