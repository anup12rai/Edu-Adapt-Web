function analyticsView(){
  const d=app.data, days=[];
  for(let i=6;i>=0;i--){const date=new Date(d.today+'T12:00:00');date.setDate(date.getDate()-i);days.push(date)}
  const values=days.map(date=>d.sessions.filter(s=>s.date===dateKey(date)).reduce((n,s)=>n+s.minutes,0));
  const max=Math.max(60,...values);
  return heading('Analytics','Review progress, focus time and subject risks.')+
    '<div class="grid"><section class="card"><h2>Focus time · 7 days</h2><div class="chart">'+
    days.map((date,i)=>'<div class="bar" title="'+values[i]+' minutes"><i style="height:'+Math.max(2,values[i]/max*100)+'%"></i>'+
      '<span>'+date.toLocaleDateString(undefined,{weekday:'short'})+'</span></div>').join('')+'</div></section>'+
    '<section class="card"><h2>Subject progress</h2>'+progressList(d.analysis)+'</section></div>'+
    '<section class="card" style="margin-top:18px"><h2>Risk and recommendations</h2>'+
    (d.analysis.map(a=>'<div class="row"><div><b>'+e(a.name)+'</b><p class="small">'+e(a.recommendation)+
      ' · '+a.remaining+' min remaining · '+a.focus_minutes+' min logged</p></div><span class="badge '+a.risk+'">'+a.risk+'</span></div>').join('')||
      empty('Add subjects to see recommendations.'))+'</section>';
}
