function reflection(){
  const note=state.reflections.find(r=>r.week===state.week)?.note||'';
  return head('Weekly reflection','Record what worked and what you want to improve.')+
    '<section class="card"><h2>Week of '+fmtDate(state.week)+'</h2><form id="reflection-form" style="margin-top:16px"><label>Reflection<textarea name="note" required maxlength="5000">'+esc(note)+'</textarea></label><button class="primary">Save reflection</button></form></section>'+
    '<section class="card" style="margin-top:18px"><h2>Past reflections</h2>'+
    (state.reflections.filter(r=>r.week!==state.week).map(r=>'<div class="row"><div><b>'+fmtDate(r.week)+'</b><p class="muted">'+esc(r.note)+'</p></div></div>').join('')||empty('No previous reflections.'))+'</section>';
}
