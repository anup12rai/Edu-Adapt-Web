// Optional check with Node's built-in modules. The application does not require Node.
const fs=require('node:fs'), path=require('node:path'), vm=require('node:vm');
const root=path.join(__dirname,'..','frontend');
const sample={user:{id:1,name:'Student',email:'student@example.test',daily_minutes:120},
  subjects:[],units:[],topics:[],tasks:[],sessions:[],analysis:[],notifications:[],reflections:[],
  today:'2026-07-01',week:'2026-06-28'};
async function check(page){
  const elements=new Map();
  const element=key=>{
    if(!elements.has(key))elements.set(key,{innerHTML:'',textContent:'',style:{},open:false});
    return elements.get(key);
  };
  const context=vm.createContext({document:{querySelector:element,addEventListener(){},documentElement:{dataset:{}}},
    window:{matchMedia:()=>({matches:false,addEventListener(){}}),addEventListener(){}},
    localStorage:{getItem:()=>null,setItem(){}},
    location:{pathname:'/'+page+'.html'},fetch:async()=>({ok:true,json:async()=>sample}),
    setTimeout,clearTimeout,setInterval,clearInterval,Date,console});
  const html=fs.readFileSync(path.join(root,page+'.html'),'utf8');
  for(const match of html.matchAll(/src="([^"]+\.js)"/g)){
    vm.runInContext(fs.readFileSync(path.join(root,match[1]),'utf8'),context,{filename:match[1]});
  }
  await new Promise(resolve=>setImmediate(resolve));
  if(!element('#app').innerHTML)throw Error(page+' did not render');
  if(page==='dashboard'){
    const lengths=vm.runInContext('Object.values(views).map(view=>view().length)',context);
    if(lengths.some(n=>!n))throw Error('A workspace view did not render');
    // Planned minutes count on the completion day; older tasks without one use the planned day.
    const minutes=vm.runInContext(`app.data.tasks=[
      {date:'2026-06-30',minutes:25,done:1,completed_on:'2026-07-01'},
      {date:'2026-06-29',minutes:40,done:1,completed_on:null},
      {date:'2026-06-30',minutes:15,done:0,completed_on:null}];
      app.data.sessions=[{date:'2026-07-01',minutes:10}];
      [...analyticsView().matchAll(/title="(\\d+) total minutes"/g)].map(m=>+m[1]).join()`,context);
    if(minutes!=='0,0,0,0,40,0,35')throw Error('Daily study activity is wrong: '+minutes);
    // Today: unfinished blocks first, work finished today included, overdue days on their own cards.
    const cards=tab=>vm.runInContext(`app.plannerTab='${tab}';plannerView().split('<section').slice(1)
      .map(c=>[...c.matchAll(/<b>([^<]+)</g)].map(m=>m[1]).join()).join('|')`,context);
    vm.runInContext(`app.data.tasks=[
      {id:1,topic:'A',date:'2026-06-28',minutes:25,done:1,completed_on:'2026-06-28'},
      {id:2,topic:'B',date:'2026-06-29',minutes:25,done:0,completed_on:null},
      {id:3,topic:'C',date:'2026-06-30',minutes:25,done:1,completed_on:'2026-07-01'},
      {id:4,topic:'D',date:'2026-06-30',minutes:25,done:0,completed_on:null},
      {id:5,topic:'E',date:'2026-07-01',minutes:25,done:0,completed_on:null}]`,context);
    if(cards('today')!=='E,C|D|B')throw Error('Planner today tab is wrong: '+cards('today'));
    if(cards('history')!=='C,E|D|B|A')throw Error('Planner history tab is wrong: '+cards('history'));
    const dash=vm.runInContext('dashboardView()',context);
    const plan=dash.slice(dash.indexOf('task-scroll'),dash.indexOf('Subject progress'));
    const names=[...plan.matchAll(/<b>([^<]+)</g)].map(m=>m[1]).join();
    if(names!=='B,D,E,C'||!dash.includes('<strong>1/4</strong>'))throw Error('Dashboard plan is wrong: '+names);
    if(!dash.includes('2 unfinished blocks')||!dash.includes('No deadlines set'))throw Error('Dashboard reminders are wrong');
    // Weeks run from Sunday to Saturday; 2026-07-01 is a Wednesday.
    const calendar=vm.runInContext('calendarView()',context);
    const labels=[...calendar.matchAll(/class="weekday">(\w+)/g)].map(m=>m[1]).join();
    const blanks=calendar.split('<div></div>').length-1;
    if(labels!=='Sun,Mon,Tue,Wed,Thu,Fri,Sat'||blanks!==3)throw Error('Calendar week is wrong: '+labels+' '+blanks);
    const weeks=vm.runInContext(`app.data.week='2026-12-27';app.data.reflections=[{week:'2026-12-20',note:'x'}];reflectionView()`,context);
    if(!weeks.includes('This week · Dec 27 – Jan 2<')||!weeks.includes('Dec 20 – Dec 26, 2026'))throw Error('Reflection week is wrong');
  }
}
(async()=>{for(const page of ['index','login','register','dashboard'])await check(page);
  console.log('Frontend scripts and workspace views rendered successfully.');})().catch(error=>{console.error(error);process.exitCode=1});
