function subjects(){
  return head('Subjects','Organize your subjects, units and topics.',button('Import TU BCA Semester 4','import')+button('Add subject','subject-add'))+
    '<div class="stack">'+(state.subjects.length?state.subjects.map(s=>{
      const units=state.units.filter(n=>n.subject_id===s.id);
      return '<section class="card"><div class="subject-head"><div><h2>'+esc(s.name)+'</h2><p class="small">'+
        (s.course_code?esc(s.course_code)+' · ':'')+'Credits '+(s.credits||'—')+' · Priority '+s.priority+'/5 · Difficulty '+s.difficulty+'/5 · '+fmtDate(s.deadline)+'</p></div>'+
        '<div class="actions">'+button('Edit','subject-edit',s.id,'secondary')+button('Delete','subject-delete',s.id,'danger')+'</div></div>'+
        units.map(n=>'<div class="unit"><div class="section-head"><h3>'+esc(n.name)+'</h3><div class="actions">'+button('Rename','unit-edit',n.id,'link')+
          button('Delete','unit-delete',n.id,'danger')+button('Add topic','topic-add',n.id,'link')+'</div></div>'+
          (state.topics.filter(t=>t.unit_id===n.id).map(t=>'<div class="row"><div><div class="row-title">'+esc(t.name)+'</div><span class="small">'+t.minutes+' min · Weight '+t.weight+'</span></div>'+
            '<div class="actions"><label style="display:flex;align-items:center"><input style="width:auto" type="checkbox" data-topic="'+t.id+'" '+(t.done?'checked':'')+'> Done</label>'+
            button('Edit','topic-edit',t.id,'link')+button('Delete','topic-delete',t.id,'danger')+'</div></div>').join('')||empty('No topics yet.'))+'</div>').join('')+
        '<div style="margin-top:16px">'+button('Add unit','unit-add',s.id,'secondary')+'</div></section>';
    }).join(''):empty('Start by adding a subject or importing the sample syllabus.'))+'</div>';
}
