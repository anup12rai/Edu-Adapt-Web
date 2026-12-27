function reflectionView(){
  const d=app.data, note=d.reflections.find(r=>r.week===d.week)?.note||'';
  return heading('Weekly reflection','Record what worked and what to improve.')+
    '<section class="card"><h2>Week of '+formatDate(d.week)+'</h2><form data-submit="reflection" style="margin-top:14px">'+
    '<label>Reflection<textarea name="note" maxlength="5000" required>'+e(note)+'</textarea></label>'+
    '<button class="btn">Save reflection</button></form></section>'+
    '<section class="card" style="margin-top:18px"><h2>Previous weeks</h2>'+
    (d.reflections.filter(r=>r.week!==d.week).map(r=>'<div class="row"><div><b>'+formatDate(r.week)+'</b><p class="muted">'+e(r.note)+'</p></div></div>').join('')||
      empty('No previous reflections.'))+'</section>';
}
