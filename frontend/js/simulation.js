function simulationView(){
  return heading('Study simulation','Explore a target GPA using practice grade points and study time.')+
    '<div class="grid"><section class="card"><h2>Study scenario</h2><form data-submit="simulate" style="margin-top:14px">'+
    field('Target GPA','gpa','number',3.8,'required min="0" max="4" step=".01"')+
    field('Minutes per day','minutes','number',app.data.user.daily_minutes,'required min="15" max="720"')+
    field('Days available','days','number',7,'required min="1" max="365"')+
    '<button class="btn">Calculate estimate</button></form><div id="simulation-result"></div></section>'+
    '<section class="card"><h2>Practice grade</h2>'+
    (app.data.subjects.length?'<form data-submit="assessment" style="margin-top:14px">'+selectField('Subject','subject_id',subjectChoices())+
    field('Grade points (0–4)','grade','number',3,'required min="0" max="4" step=".01"')+
    '<button class="btn secondary">Save practice grade</button></form>':empty('Add a subject first.'))+
    '<p class="small" style="margin-top:12px">The latest grade per subject is weighted by credits. Estimates are illustrative and unvalidated.</p></section></div>';
}
async function showSimulation(data){
  const result=await request('simulate',data);
  document.querySelector('#simulation-result').innerHTML='<div class="notice" style="margin-top:16px"><h3>Coverage '+result.coverage+'%</h3>'+
    progress(result.coverage)+(result.available?'<p>Estimated GPA '+result.predicted+' · '+result.chance+'% illustrative chance</p>':'')+
    '<p class="small">'+e(result.message)+'</p></div>';
}
