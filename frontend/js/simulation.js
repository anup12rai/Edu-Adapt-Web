function simulation(){
  return head('Study simulation','Explore a hypothetical study schedule and target GPA.')+
    '<section class="card"><form id="simulation-form">'+
    field('Study minutes per day','minutes','number',state.user.daily_minutes,'required min="15" max="720"')+
    field('Days available','days','number',7,'required min="1" max="365"')+
    field('Target GPA','gpa','number',3.8,'required min="0" max="4" step="0.01"')+
    '<button class="primary">Calculate estimate</button></form><div id="simulation-result"></div></section>'+
    '<section class="card" style="margin-top:18px"><h2>Record practice grade</h2>'+
    (state.subjects.length?'<form id="assessment-form" style="margin-top:16px">'+
      select('Subject','subject_id',subjectOptions())+field('Practice grade points (0–4)','grade','number',3,'required min="0" max="4" step="0.01"')+
      '<button class="secondary">Save practice grade</button></form>':empty('Add a subject first.'))+
    '<p class="small" style="margin-top:12px">The estimate uses the latest practice grade for each subject and its credit hours.</p></section>'+
    '<section class="card" style="margin-top:18px"><h2>Exam readiness</h2>'+
    (state.subjects.filter(s=>s.deadline).map(s=>{
      const a=state.analysis.find(x=>x.subject_id===s.id);
      const days=Math.max(0,Math.round((new Date(s.deadline+'T12:00:00')-new Date(state.today+'T12:00:00'))/86400000)+1);
      const coverage=a.remaining?Math.min(100,Math.round(days*state.user.daily_minutes/a.remaining*100)):100;
      return '<div class="row"><div style="flex:1"><b>'+esc(s.name)+'</b><div class="small">'+fmtDate(s.deadline)+
        ' · '+coverage+'% coverage if all daily time goes to this subject</div>'+progress(coverage)+'</div></div>';
    }).join('')||empty('Add a subject deadline to estimate readiness.'))+'</section>';
}
async function showSimulation(data){
  const result=await api('simulate',data);
  document.querySelector('#simulation-result').innerHTML='<div style="margin-top:20px"><h2>Work coverage · '+result.coverage+'%</h2>'+
    progress(result.coverage)+(result.available?'<h2 style="margin-top:16px">Estimated GPA '+result.predicted+
      ' · '+result.chance+'% illustrative chance of reaching target</h2>':'')+
    '<p class="muted" style="margin-top:12px">'+esc(result.message)+'</p></div>';
}
