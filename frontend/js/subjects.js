function subjectsView(){
  const d=app.data;
  const cards=d.subjects.map(s=>{
    const units=d.units.filter(n=>n.subject_id===s.id);
    return '<section class="card"><div class="section-head"><div><h2>'+e(s.name)+'</h2><p class="small">'+
      (s.course_code?e(s.course_code)+' · ':'')+'Credits '+(s.credits||'—')+' · Priority '+s.priority+'/5 · Difficulty '+s.difficulty+'/5 · '+formatDate(s.deadline)+'</p></div>'+
      '<div class="actions">'+btn('Edit','subject_edit',s.id,'secondary')+btn('Delete','subject_delete',s.id,'danger')+'</div></div>'+
      units.map(n=>'<details class="unit"><summary>'+e(n.name)+'</summary><div class="actions" style="margin:10px 0">'+
        btn('Rename','unit_edit',n.id,'ghost')+btn('Delete','unit_delete',n.id,'danger')+btn('Add topic','topic_add',n.id,'secondary')+'</div>'+
        (d.topics.filter(t=>t.unit_id===n.id).map(t=>'<div class="row"><div><b>'+e(t.name)+'</b><div class="small">'+t.minutes+' min · Weight '+t.weight+'</div></div>'+
          '<div class="actions">'+btn(t.done?'Mark pending':'Mark done','topic_toggle',t.id,'ghost')+btn('Edit','topic_edit',t.id,'ghost')+
          btn('Delete','topic_delete',t.id,'danger')+'</div></div>').join('')||empty('No topics yet.'))+'</details>').join('')+
      '<div style="margin-top:14px">'+btn('Add unit','unit_add',s.id,'secondary')+'</div></section>';
  }).join('');
  return heading('Subjects','Organize courses, units and study topics.',btn('Import TU BCA Semester 4','import','','secondary')+btn('Add subject','subject_add'))+
    '<div class="stack">'+(cards||empty('Add a subject or import the semester to begin.'))+'</div>';
}
