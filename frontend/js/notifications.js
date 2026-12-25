function deadlineAlerts(){
  return state.subjects.filter(s=>s.deadline &&
    (new Date(s.deadline+'T12:00:00')-new Date(state.today+'T12:00:00'))/86400000<=7 &&
    state.analysis.find(a=>a.subject_id===s.id)?.remaining>0);
}
