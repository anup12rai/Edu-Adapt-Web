// Sunday to Saturday, for example "Dec 27 – Jan 2".
function weekDates(start){
  const first=new Date(start+'T12:00:00'), last=new Date(first);
  last.setDate(last.getDate()+6);
  const label=date=>date.toLocaleDateString(undefined,{month:'short',day:'numeric'});
  return {range:label(first)+' – '+label(last),year:last.getFullYear()};
}
function reflectionView(){
  const d=app.data, note=d.reflections.find(r=>r.week===d.week)?.note||'';
  return heading('Weekly reflection','Record what worked and what to improve.')+
    '<section class="card"><h2>This week · '+weekDates(d.week).range+'</h2><form data-submit="reflection" style="margin-top:14px">'+
    '<label>Reflection<textarea name="note" maxlength="5000" required>'+e(note)+'</textarea></label>'+
    '<button class="btn">Save reflection</button></form></section>'+
    '<section class="card" style="margin-top:18px"><h2>Previous weeks</h2>'+
    (d.reflections.filter(r=>r.week!==d.week).map(r=>{const week=weekDates(r.week);return '<div class="row"><div><b>'+week.range+', '+week.year+'</b><p class="muted">'+e(r.note)+'</p></div></div>'}).join('')||
      empty('No previous reflections.'))+'</section>';
}
