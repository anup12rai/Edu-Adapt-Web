function analytics(){
  const days=Array.from({length:7},(_,i)=>{const d=new Date();d.setDate(d.getDate()-6+i);return d});
  const vals=days.map(d=>state.sessions.filter(s=>s.date===dateKey(d)).reduce((a,s)=>a+s.minutes,0));
  const max=Math.max(60,...vals);
  return head('Performance analytics','Review completed topics, focus time and study risks.')+
    '<div class="grid"><section class="card"><h2>Focus time · last 7 days</h2><div class="chart">'+
    days.map((d,i)=>'<div class="barcol" title="'+vals[i]+' minutes"><i style="height:'+Math.max(2,vals[i]/max*100)+'%"></i><span>'+d.toLocaleDateString(undefined,{weekday:'short'})+'</span></div>').join('')+
    '</div><p class="small">Minutes studied each day</p></section><section class="card"><h2>Subject progress</h2>'+progressRows()+'</section></div>'+
    '<section class="card" style="margin-top:18px"><h2>Risk and recommendations</h2>'+
    (state.analysis.map(a=>'<div class="row"><div><div class="row-title">'+esc(a.name)+'</div><p class="small">'+esc(a.recommendation)+' · '+a.remaining+' min remaining</p></div><span class="badge '+a.risk+'">'+a.risk+'</span></div>').join('')||empty('Add subjects and topics to see recommendations.'))+'</section>';
}
