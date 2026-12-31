
function analyticsView(){
  const d = app.data;
  const days = [];

  // Last 7 days.
  for(let i = 6; i >= 0; i--){
    const date = new Date(d.today + 'T12:00:00');
    date.setDate(date.getDate() - i);
    days.push(date);
  }

  // Combined daily minutes:
  // Focus sessions + completed Planner tasks.
  const values = days.map(date => {
    const key = dateKey(date);

    const focusMinutes = d.sessions
      .filter(s => s.date === key)
      .reduce((total, s) => total + Number(s.minutes), 0);

    // Count a task on the day it was completed, not the day it was planned.
    // Tasks completed before that day was recorded use their planned date.
    const completedMinutes = d.tasks
      .filter(t =>
        (t.completed_on || t.date) === key &&
        (
          t.done === true ||
          t.done === 1 ||
          t.done === "1"
        )
      )
      .reduce((total, t) => total + Number(t.minutes), 0);

    return focusMinutes + completedMinutes;
  });

  const max = Math.max(60, ...values);

  return heading(
    'Analytics',
    'Track daily study time and completed tasks.'
  ) +

  '<div class="grid">' +

    // Single combined graph.
    '<section class="card">' +
      '<h2>Daily study activity · 7 days</h2>' +
      '<div class="chart">' +

        days.map((date, i) =>
          '<div class="bar" title="' +
            values[i] + ' total minutes">' +

            '<i style="height:' +
              (values[i] > 0
                ? Math.max(2, values[i] / max * 100)
                : 0) +
            '%"></i>' +

            '<span>' +
              date.toLocaleDateString(undefined, {
                weekday: 'short'
              }) +
            '</span>' +

          '</div>'
        ).join('') +

      '</div>' +

      '<p class="small">Includes focus session minutes and completed Planner task minutes.</p>' +
    '</section>' +

    // Subject progress.
    '<section class="card">' +
      '<h2>Subject progress</h2>' +
      progressList(d.analysis) +
    '</section>' +

  '</div>' +

  // Risk and recommendations.
  '<section class="card" style="margin-top:18px">' +
    '<h2>Risk and recommendations</h2>' +

    (
      d.analysis.map(a =>
        '<div class="row">' +

          '<div>' +
            '<b>' + e(a.name) + '</b>' +

            '<p class="small">' +
              e(a.recommendation) +
              ' · ' + a.remaining + ' min remaining' +
              ' · ' + a.focus_minutes + ' min logged' +
            '</p>' +
          '</div>' +

          '<span class="badge ' + a.risk + '">' +
            a.risk +
          '</span>' +

        '</div>'
      ).join('') ||

      empty('Add subjects to see recommendations.')
    ) +

  '</section>';
}
