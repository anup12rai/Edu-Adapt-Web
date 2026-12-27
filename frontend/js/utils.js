const escapeHtml = value => String(value ?? '').replace(/[&<>"']/g, c =>
  ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const e = escapeHtml;
const paths = {
  brand:'<path d="M2 8l10-5 10 5-10 5z M6 10v7l6 3 6-3v-7"/>',
  dashboard:'<rect x="3" y="3" width="8" height="8" rx="2"/><rect x="14" y="3" width="7" height="8" rx="2"/><rect x="3" y="14" width="8" height="7" rx="2"/><rect x="14" y="14" width="7" height="7" rx="2"/>',
  subjects:'<path d="M3 5c4-1 6 0 9 2 3-2 5-3 9-2v14c-4-1-6 0-9 2-3-2-5-3-9-2z M12 7v14"/>',
  planner:'<rect x="4" y="4" width="16" height="17" rx="3"/><path d="M8 10l2 2 5-5 M8 16h8"/>',
  calendar:'<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M7 3v4 M17 3v4 M3 10h18"/>',
  analytics:'<path d="M4 20V4 M4 20h17 M8 16v-5 M13 16V7 M18 16V4"/>',
  focus:'<circle cx="12" cy="13" r="8"/><path d="M12 9v5l3 2 M9 2h6"/>',
  simulation:'<path d="M9 3h6 M10 3v7L4 19c-1 2 0 2 2 2h12c2 0 3 0 2-2l-6-9V3 M7 15h10"/>',
  reflection:'<path d="M5 3h14v18H5z M8 8h8 M8 12h8 M8 16h5"/>',
  profile:'<circle cx="12" cy="8" r="4"/><path d="M4 21c0-6 16-6 16 0"/>',
  clock:'<circle cx="12" cy="12" r="9"/><path d="M12 6v6l4 3"/>'
};
function icon(name){
  return '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">'+(paths[name]||paths.brand)+'</svg>';
}
function brand(){return '<div class="brand"><span class="brand-mark">'+icon('brand')+'</span><span>EduAdapt<small>Study workspace</small></span></div>'}
function btn(label, action, id='', style=''){
  return '<button type="button" class="btn '+style+'" data-action="'+e(action)+'" data-id="'+e(id)+'">'+e(label)+'</button>';
}
function link(label, page, style=''){return '<a class="btn '+style+'" href="'+page+'.html">'+e(label)+'</a>'}
function heading(title, subtitle, actions=''){
  return '<div class="page-heading"><div><h1>'+e(title)+'</h1><p class="muted">'+e(subtitle)+'</p></div><div class="actions">'+actions+'</div></div>';
}
function field(label, name, type='text', value='', attrs=''){
  return '<label>'+e(label)+'<input name="'+e(name)+'" type="'+type+'" value="'+e(value)+'" '+attrs+'></label>';
}
function selectField(label, name, options, value=''){
  return '<label>'+e(label)+'<select name="'+e(name)+'" required>'+options.map(([id, label])=>
    '<option value="'+e(id)+'" '+(String(id)===String(value)?'selected':'')+'>'+e(label)+'</option>').join('')+'</select></label>';
}
function progress(value){return '<div class="progress"><i style="width:'+Math.max(0,Math.min(100,Number(value)||0))+'%"></i></div>'}
function empty(message){return '<p class="empty">'+e(message)+'</p>'}
function dateKey(date){return date.getFullYear()+'-'+String(date.getMonth()+1).padStart(2,'0')+'-'+String(date.getDate()).padStart(2,'0')}
function formatDate(value){return value?new Date(value+'T12:00:00').toLocaleDateString(undefined,{month:'short',day:'numeric',year:'numeric'}):'No deadline'}
function subjectChoices(){return app.data.subjects.map(s=>[s.id,s.name])}
function levels(){return [1,2,3,4,5].map(n=>[n,n])}
function taskList(tasks){
  return tasks.length?tasks.map(t=>'<div class="row"><div><b>'+e(t.topic)+'</b><div class="small">'+e(t.subject)+' · '+t.minutes+' min · '+formatDate(t.date)+'</div></div>'+
    (t.done?'<span class="badge Low">Done</span>':btn('Complete','task_done',t.id,'secondary'))+'</div>').join(''):empty('No study blocks yet.');
}
function progressList(items){
  return items.length?items.map(a=>'<div class="row"><div style="flex:1"><b>'+e(a.name)+'</b>'+progress(a.percent)+'</div><span class="small">'+a.percent+'%</span></div>').join(''):empty('Add a subject to see progress.');
}
