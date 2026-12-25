const root = document.querySelector('#app');
const dialog = document.querySelector('#dialog');
const icons = {
  brand:'<path d="M3 7l9-4 9 4-9 4-9-4z M6 9v7l6 3 6-3V9"/>',
  dashboard:'<rect x="3" y="3" width="8" height="8" rx="2"/><rect x="14" y="3" width="7" height="8" rx="2"/><rect x="3" y="14" width="8" height="7" rx="2"/><rect x="14" y="14" width="7" height="7" rx="2"/>',
  subjects:'<path d="M4 5c4-1 6 0 8 2 2-2 4-3 8-2v13c-4-1-6 0-8 2-2-2-4-3-8-2z M12 7v13"/>',
  planner:'<rect x="4" y="4" width="16" height="17" rx="3"/><path d="M8 9l2 2 5-5 M8 15h8"/>',
  calendar:'<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M7 3v4 M17 3v4 M3 10h18"/>',
  analytics:'<path d="M4 20V4 M4 20h17 M8 16v-5 M13 16V7 M18 16V4"/>',
  focus:'<circle cx="12" cy="13" r="8"/><path d="M12 9v5l3 2 M9 2h6 M12 2v3"/>',
  simulation:'<path d="M9 3h6 M10 3v7L4 19c-.5 1 0 2 2 2h12c2 0 2.5-1 2-2l-6-9V3 M7 15h10"/>',
  reflection:'<path d="M5 3h14v18H5z M8 8h8 M8 12h8 M8 16h5"/>',
  settings:'<circle cx="12" cy="12" r="3"/><path d="M10 3h4l1 3 3 1 3 2-1 4 1 3-3 2-3 1-1 3h-4l-1-3-3-1-3-2 1-3-1-4 3-2 3-1z"/>',
  check:'<path d="M4 12l5 5L20 6"/>', clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l4 2"/>',
  target:'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>'
};
const icon = key => '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">'+(icons[key]||icons.check)+'</svg>';
const esc = v => String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const brand = () => '<div class="brand"><div class="mark">'+icon('brand')+'</div><div>EduAdapt<small>Study workspace</small></div></div>';
const pages = ['Dashboard','Subjects','Planner','Calendar','Analytics','Focus','Simulation','Reflection','Settings'];

const routes={Dashboard:'dashboard',Subjects:'subjects',Planner:'planner',Calendar:'calendar',Analytics:'analytics',Focus:'focus',Simulation:'simulation',Reflection:'reflection',Settings:'profile'};
const file=location.pathname.split('/').pop().replace('.html','')||'index';
let state=null, page=Object.keys(routes).find(k=>routes[k]===file)||'Dashboard', authMode=file==='register'?'register':'login', month=new Date(), timer={left:1500,running:false,end:0}, tickHandle;
let toastHandle;
function toast(msg){
  const el=document.querySelector('#toast'); el.textContent=msg; el.style.display='block';
  clearTimeout(toastHandle); toastHandle=setTimeout(()=>el.style.display='none',3500);
}
async function refresh(){state=await api('dashboard');render()}
function field(title,name,type='text',value='',attrs=''){
  return '<label>'+esc(title)+'<input name="'+name+'" type="'+type+'" value="'+esc(value)+'" '+attrs+'></label>';
}
function select(title,name,options,selected=''){
  return '<label>'+esc(title)+'<select name="'+name+'" required>'+options.map(([v,t])=>
    '<option value="'+esc(v)+'" '+(String(v)===String(selected)?'selected':'')+'>'+esc(t)+'</option>').join('')+'</select></label>';
}
const levels=()=>[1,2,3,4,5].map(n=>[n,String(n)]);
const subjectOptions=()=>state.subjects.map(s=>[s.id,s.name]);
const button=(title,act,id='',cls='primary')=>'<button type="button" class="'+cls+'" data-act="'+act+'" data-id="'+esc(id)+'">'+esc(title)+'</button>';
const empty=t=>'<p class="empty">'+esc(t)+'</p>';
const progress=n=>'<div class="progress"><i style="width:'+Math.max(0,Math.min(100,n))+'%"></i></div>';
const head=(title,desc,actions='')=>'<div class="page-head"><div><h1>'+esc(title)+'</h1><p class="muted">'+esc(desc)+'</p></div><div class="actions">'+actions+'</div></div>';
const fmtDate=s=>s?new Date(s+'T12:00:00').toLocaleDateString(undefined,{month:'short',day:'numeric',year:'numeric'}):'No deadline';
const dateKey=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
function render(){
  if(!state){auth();return}
  const u=state.user;
  root.innerHTML='<div class="shell"><aside class="sidebar">'+brand()+'<div class="nav-label">Workspace</div><nav>'+
    pages.map(p=>'<button data-act="page" data-id="'+p+'" class="'+(p===page?'active':'')+'">'+icon(p.toLowerCase())+(p==='Settings'?'Profile':p)+'</button>').join('')+
    '</nav><div class="side-bottom"><button data-act="logout">'+icon('settings')+'Log out</button></div></aside>'+
    '<main class="main"><header class="top"><div><div class="eyebrow">Academic workspace</div><div class="date">'+
    new Date().toLocaleDateString(undefined,{weekday:'long',month:'long',day:'numeric'})+'</div></div>'+
    '<div class="identity"><div class="avatar">'+esc(u.name[0].toUpperCase())+'</div><span>'+esc(u.name)+'</span></div></header>'+
    views[page]()+'</main></div>';
  updateTimer();
}
function settings(){
  return head('Profile','Manage your profile and daily study time.')+'<section class="card"><form id="profile-form">'+
    field('Name','name','text',state.user.name,'required maxlength="100"')+
    field('Daily study minutes','daily_minutes','number',state.user.daily_minutes,'required min="15" max="720"')+
    '<button class="primary">Save profile</button></form><div class="actions" style="margin-top:18px">'+button('Log out','logout','','secondary')+
    button('Delete account','delete-account','','danger')+'</div></section>';
}
const views={Dashboard:dashboard,Subjects:subjects,Planner:planner,Calendar:calendar,Analytics:analytics,Focus:focus,Simulation:simulation,Reflection:reflection,Settings:settings};

function modal(title,action,fields,extra={}){
  document.querySelector('#dialog-content').innerHTML='<div class="dialog-head"><h2>'+esc(title)+'</h2>'+
    '<button class="close" type="button" data-act="close" aria-label="Close">×</button></div>'+
    '<form id="modal-form" data-action="'+action+'" data-extra="'+esc(JSON.stringify(extra))+'">'+fields+
    '<button class="primary">Save</button></form>';
  dialog.showModal();
}
async function perform(action,data={},message='Saved.'){
  await api(action,data);
  if(dialog.open)dialog.close();
  await refresh();
  if(message)toast(message);
}
async function onAction(act,id){
  switch(act){
    case 'switch-auth':location.href=authMode==='login'?'register.html':'login.html';break;
    case 'close':dialog.close();break;
    case 'page':location.href=routes[id]+'.html';break;
    case 'go-planner':location.href='planner.html';break;
    case 'go-analytics':location.href='analytics.html';break;
    case 'logout':await api('logout');clearInterval(tickHandle);timer={left:1500,running:false,end:0};location.href='login.html';break;
    case 'subject-add':
    case 'subject-edit':{
      const s=act==='subject-edit'?state.subjects.find(x=>x.id===Number(id)):null;
      modal(s?'Edit subject':'Add subject',s?'subject_edit':'subject_add',
        field('Subject name','name','text',s?.name||'','required maxlength="120"')+
        '<div class="fields">'+select('Priority','priority',levels(),s?.priority||3)+select('Difficulty','difficulty',levels(),s?.difficulty||3)+'</div>'+
        field('Credit hours (optional)','credits','number',s?.credits||'','min="1" max="30"')+
        field('Deadline (optional)','deadline','date',s?.deadline||''),s?{id:s.id}:{});break;
    }
    case 'subject-delete':
      if(confirm('Delete this subject and all its units, topics and study records?'))
        await perform('subject_delete',{id:Number(id)},'Subject deleted.');
      break;
    case 'unit-add':modal('Add unit','unit_add',field('Unit name','name','text','','required maxlength="120"'),{subject_id:Number(id)});break;
    case 'unit-edit':{
      const n=state.units.find(x=>x.id===Number(id));
      modal('Rename unit','unit_edit',field('Unit name','name','text',n.name,'required maxlength="120"'),{id:n.id});break;
    }
    case 'unit-delete':
      if(confirm('Delete this unit and its topics?'))await perform('unit_delete',{id:Number(id)},'Unit deleted.');
      break;
    case 'topic-edit':{
      const t=state.topics.find(x=>x.id===Number(id));
      modal('Edit topic','topic_edit',field('Topic name','name','text',t.name,'required maxlength="160"')+
        field('Estimated minutes','minutes','number',t.minutes,'required min="5" max="600"')+
        select('Topic weight','weight',levels(),t.weight),{id:t.id});break;
    }
    case 'topic-delete':
      if(confirm('Delete this topic and its scheduled tasks?'))await perform('topic_delete',{id:Number(id)},'Topic deleted.');
      break;
    case 'topic-add':modal('Add topic','topic_add',field('Topic name','name','text','','required maxlength="160"')+
      field('Estimated minutes','minutes','number',30,'required min="5" max="600"')+select('Topic weight','weight',levels(),3),{unit_id:Number(id)});break;
    case 'import':
      if(confirm('Import all six TU BCA semester 4 courses, units and topics?'))await perform('import',{},'Semester imported.');
      break;
    case 'generate':await perform('generate',{},'Today’s plan generated.');break;
    case 'pdf-week':await downloadPlan(7);break;
    case 'pdf-month':await downloadPlan(30);break;
    case 'task-done':await perform('task_done',{id:Number(id)},'Task completed.');break;
    case 'prev-month':month=new Date(month.getFullYear(),month.getMonth()-1,1);render();break;
    case 'next-month':month=new Date(month.getFullYear(),month.getMonth()+1,1);render();break;
    case 'this-month':month=new Date();render();break;
    case 'timer-toggle':toggleTimer();break;
    case 'timer-reset':case 'timer-25':resetTimer(1500);break;
    case 'timer-5':resetTimer(300);break;
    case 'delete-account':modal('Delete account','delete_account',field('Current password','password','password','','required')+
      '<p class="muted">Your profile and study records will be permanently deleted.</p>');break;
  }
}
document.addEventListener('click',async e=>{
  const b=e.target.closest('[data-act]');if(!b)return;
  try{await onAction(b.dataset.act,b.dataset.id)}catch(err){toast(err.message)}
});
document.addEventListener('change',async e=>{
  if(!e.target.matches('[data-topic]'))return;
  try{await perform('topic_toggle',{id:Number(e.target.dataset.topic),done:Number(e.target.checked)})}
  catch(err){toast(err.message);render()}
});
document.addEventListener('submit',async e=>{
  e.preventDefault();
  const form=e.target, data=Object.fromEntries(new FormData(form));
  const submit=form.querySelector('button[type="submit"],button:not([type])');
  if(submit)submit.disabled=true;
  try{
    if(form.id==='auth-form'){await api(authMode,data);location.href='dashboard.html'}
    else if(form.id==='modal-form'){
      if(form.dataset.action==='delete_account'){await api('delete_account',data);location.href='index.html'}
      else await perform(form.dataset.action,{...data,...JSON.parse(form.dataset.extra)})
    }
    else if(form.id==='profile-form'){await perform('profile',data,'Profile saved.')}
    else if(form.id==='session-form'){await perform('session',data,'Study session logged.')}
    else if(form.id==='reflection-form'){await perform('reflection',data,'Reflection saved.')}
    else if(form.id==='simulation-form'){await showSimulation(data)}
    else if(form.id==='assessment-form'){await perform('assessment',data,'Practice grade saved.')}
  }catch(err){toast(err.message)}
  finally{if(submit)submit.disabled=false}
});

if(file==='index'){
  root.innerHTML='<main class="auth"><div class="card auth-card">'+brand()+'<h1>Plan your semester</h1><p class="muted">Organize subjects, build daily study plans and track your progress with EduAdapt.</p><div class="actions" style="margin-top:20px"><a class="primary" href="login.html">Log in</a><a class="secondary" href="register.html">Create account</a></div></div></main>';
}else if(file==='login'||file==='register'){auth()}
else{api('dashboard').then(s=>{state=s;render()}).catch(()=>location.href='login.html')}

