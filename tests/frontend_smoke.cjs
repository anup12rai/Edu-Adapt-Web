// Optional browser-script smoke test using only Node's built-in modules.
const fs=require('node:fs'), vm=require('node:vm'), path=require('node:path');
const base=path.join(__dirname,'..','frontend');
const elements=new Map();
const element=s=>{
  if(!elements.has(s))elements.set(s,{innerHTML:'',textContent:'',style:{},open:false});
  return elements.get(s);
};
const sample={user:{id:1,name:'Student',daily_minutes:120},subjects:[],units:[],topics:[],tasks:[],
  sessions:[],analysis:[],reflections:[],notifications:[],today:'2026-07-01',week:'2026-06-29'};
const context=vm.createContext({document:{querySelector:element,addEventListener(){}},
  location:{pathname:'/dashboard.html'},fetch:async()=>({ok:true,json:async()=>sample}),
  setTimeout,clearTimeout,setInterval,clearInterval,console,Date});
const html=fs.readFileSync(path.join(base,'dashboard.html'),'utf8');
for(const match of html.matchAll(/src="([^"]+\.js)"/g)){
  vm.runInContext(fs.readFileSync(path.join(base,match[1]),'utf8'),context,{filename:match[1]});
}
setImmediate(()=>{
  const rendered=vm.runInContext("Object.values(views).map(view=>view().length)",context);
  if(rendered.some(n=>!n))throw Error('A view returned no content');
  console.log('Rendered '+rendered.length+' views.');
});
