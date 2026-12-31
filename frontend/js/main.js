const page=(location.pathname.split('/').pop()||'index.html').replace('.html','');
const app={data:null,events:[],calendarDays:30,calendarLoading:false,plannerTab:'today',modalExtra:{}};
const root=document.querySelector('#app');
const dialog=document.querySelector('#dialog');
const navigation=[['dashboard','Dashboard'],['subjects','Subjects'],['planner','Planner'],['calendar','Calendar'],
  ['analytics','Analytics'],['focus','Focus'],['simulation','Simulation'],['reflection','Reflection'],['profile','Profile']];
const views={dashboard:dashboardView,subjects:subjectsView,planner:plannerView,calendar:calendarView,
  analytics:analyticsView,focus:focusView,simulation:simulationView,reflection:reflectionView,profile:profileView};
let toastTimer;

function notify(message){
  const el=document.querySelector('#toast');el.textContent=message;el.style.display='block';
  clearTimeout(toastTimer);toastTimer=setTimeout(()=>el.style.display='none',3500);
}
function render(){
  if(['index','login','register'].includes(page)){root.innerHTML=authView(page);return}
  if(!app.data)return;
  // Keep the place in the task list when a block is completed.
  const scrolled=document.querySelector('.task-scroll')?.scrollTop||0;
  root.innerHTML='<div class="workspace"><aside class="sidebar">'+brand()+'<nav>'+
    navigation.map(([id,label])=>'<a class="nav-link '+(id===page?'active':'')+'" href="'+id+'.html">'+icon(id)+label+'</a>').join('')+
    '</nav><div class="side-footer">'+btn('Log out','logout','','secondary')+'</div></aside>'+
    '<main class="main"><header class="topbar"><div><div class="eyebrow">Academic workspace</div>'+
    '<div class="small">'+formatDate(app.data.today)+'</div></div><a href="profile.html" class="user-chip" title="Open profile">'+avatar(app.data.user.avatar)+'<span>'+e(app.data.user.name)+'</span></a></header>'+
    (views[page]||dashboardView)()+'</main></div>';
  if(scrolled)document.querySelector('.task-scroll').scrollTop=scrolled;
}
async function refresh(){
  app.data=await request('dashboard');
  if(page==='calendar'){
    app.calendarLoading=true;render();
    try{await loadCalendar()}finally{app.calendarLoading=false}
  }
  render();
}
function showModal(title,action,fields,extra={}){
  app.modalExtra=extra;
  dialog.innerHTML='<div class="section-head"><h2>'+e(title)+'</h2>'+
    '<button type="button" class="btn ghost" data-action="close" aria-label="Close">×</button></div>'+
    '<form data-submit="'+e(action)+'"><div class="modal-error"></div>'+fields+
    '<button class="btn" type="submit">'+(action==='delete_account'?'Delete account':'Save')+'</button></form>';
  dialog.showModal();
}
function editSubject(id){
  const s=app.data.subjects.find(x=>x.id===id)||{};
  showModal(id?'Edit subject':'Add subject',id?'subject_edit':'subject_add',
    field('Subject name','name','text',s.name||'','required maxlength="120"')+
    '<div class="form-grid">'+selectField('Priority','priority',levels(),s.priority||3)+
    selectField('Difficulty','difficulty',levels(),s.difficulty||3)+'</div>'+
    field('Credit hours (optional)','credits','number',s.credits||'','min="1" max="30"')+
    field('Deadline (optional)','deadline','date',s.deadline||''),id?{id}:{});
}
async function actionClick(action,id){
  const n=Number(id);
  switch(action){
    case 'close':dialog.close();return;
    case 'subject_add':editSubject();return;
    case 'subject_edit':editSubject(n);return;
    case 'unit_add':showModal('Add unit','unit_add',field('Unit name','name','text','','required maxlength="120"'),{subject_id:n});return;
    case 'unit_edit':{
      const u=app.data.units.find(x=>x.id===n);
      showModal('Rename unit','unit_edit',field('Unit name','name','text',u.name,'required maxlength="120"'),{id:n});return;
    }
    case 'topic_add':
    case 'topic_edit':{
      const t=action==='topic_edit'?app.data.topics.find(x=>x.id===n):null;
      showModal(t?'Edit topic':'Add topic',action,field('Topic name','name','text',t?.name||'','required maxlength="160"')+
        field('Estimated minutes','minutes','number',t?.minutes||30,'required min="5" max="600"')+
        selectField('Weight','weight',levels(),t?.weight||3),t?{id:n}:{unit_id:n});return;
    }
    case 'subject_delete':case 'unit_delete':case 'topic_delete':
      if(!confirm('Delete this item and its dependent study records?'))return;
      await request(action,{id:n});await refresh();notify('Deleted.');return;
    case 'import':
      if(!confirm('Import TU BCA semester 4 courses? Existing course codes will be skipped.'))return;
      await request('import');await refresh();notify('Semester imported.');return;
    case 'topic_toggle':{
      const t=app.data.topics.find(x=>x.id===n);
      await request(action,{id:n,done:t.done?0:1});await refresh();notify('Topic updated.');return;
    }
   
case 'generate':
  await request('generate');
  app.plannerTab='today';
  await refresh();
  notify('Today’s plan generated.');
  return;

case 'task_done': {
  const result = await request('task_done', {id: n});

  // Reload dashboard, tasks and updated Analytics calculations.
  await refresh();

  notify(result.message || 'Task completed successfully.');
  return;
}

    case 'planner_tab':
      app.plannerTab=id;render();document.querySelector('.tab[data-id="'+id+'"]').focus();return;
    case 'calendar7':case 'calendar30':
      app.calendarDays=action==='calendar7'?7:30;app.calendarLoading=true;render();
      try{await loadCalendar()}finally{app.calendarLoading=false;render()}return;
    case 'pdf7':await downloadPdf(7);return;
    case 'pdf30':await downloadPdf(30);return;
    case 'timer_toggle':toggleFocus();return;
    case 'timer25':resetFocus(1500);return;
    case 'timer5':resetFocus(300);return;
    case 'logout':await request('logout');location.href='login.html';return;
    case 'avatar_upload':document.querySelector('#avatar-file').click();return;
    case 'avatar_pick':await saveAvatar(id==='default'?null:'icon:'+id);return;
    case 'delete_account':
      showModal('Delete account','delete_account','<p class="muted">This permanently deletes your study records.</p>'+
        field('Current password','password','password','','required autocomplete="current-password"'));return;
  }
}
document.addEventListener('click',async event=>{
  const button=event.target.closest('[data-action]');
  if(!button||button.disabled)return;
  button.disabled=true;
  try{await actionClick(button.dataset.action,button.dataset.id||'')}
  catch(error){notify(error.message)}
  finally{button.disabled=false}
});
document.addEventListener('submit',async event=>{
  const form=event.target;
  if(!form.matches('[data-submit]'))return;
  event.preventDefault();
  const action=form.dataset.submit, data=Object.fromEntries(new FormData(form));
  const button=form.querySelector('button[type="submit"],button:not([type])');
  if(button)button.disabled=true;
  try{
    if(action==='simulate'){await showSimulation(data);return}
    if(action==='login'||action==='register'){
      await request(action,data);
      await request('dashboard');
      location.href='dashboard.html';return;
    }
    await request(action,{...data,...(dialog.open?app.modalExtra:{})});
    if(action==='delete_account'){location.href='index.html';return}
    if(dialog.open)dialog.close();
    await refresh();notify('Saved.');
  }catch(error){
    const area=dialog.open?dialog.querySelector('.modal-error'):document.querySelector('#auth-message');
    if(area)area.innerHTML='<div class="notice error" style="margin-top:12px">'+e(error.message)+'</div>';
    else notify(error.message);
  }finally{if(button)button.disabled=false}
});
async function start(){
  if(['index','login','register'].includes(page)){render();return}
  root.innerHTML='<main class="auth-screen"><p>Loading workspace…</p></main>';
  try{await refresh()}
  catch(error){
    if(error.status===401){location.href='login.html';return}
    root.innerHTML='<main class="auth-screen"><section class="card auth-card">'+brand()+
      '<h2>Workspace unavailable</h2><p class="notice error" style="margin:14px 0">'+e(error.message)+'</p>'+
      '<a class="btn" href="'+e(page)+'.html">Retry</a></section></main>';
  }
}
start();
