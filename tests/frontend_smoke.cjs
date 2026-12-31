// Optional check with Node's built-in modules. The application does not require Node.
const fs=require('node:fs'), path=require('node:path'), vm=require('node:vm');
const root=path.join(__dirname,'..','frontend');
const sample={user:{id:1,name:'Student',email:'student@example.test',daily_minutes:120},
  subjects:[],units:[],topics:[],tasks:[],sessions:[],analysis:[],notifications:[],reflections:[],
  today:'2026-07-01',week:'2026-06-29'};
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
  }
}
(async()=>{for(const page of ['index','login','register','dashboard'])await check(page);
  console.log('Frontend scripts and workspace views rendered successfully.');})().catch(error=>{console.error(error);process.exitCode=1});
