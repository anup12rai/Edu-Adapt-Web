
function analyticsView(){
  const d = app.data;
  const days = [];

  // Generate the last 7 days.
  for(let i = 6; i >= 0; i--){
    const date = new Date(d.today + 'T12:00:00');
    date.setDate(date.getDate() - i);
    days.push(date);
  }

  // Calculate focus time from study sessions.
  const values = days.map(date =>
    d.sessions
      .filter(s => s.date === dateKey(date))
      .reduce((total, s) => total + Number(s.minutes), 0)
  );

  const max = Math.max(60, ...values);

  // Calculate completed task minutes from Planner.
  const completedValues = days.map(date =>
    d.tasks
      .filter(t =>
        t.date === dateKey(date) &&
        (
          t.done === true ||
          t.done === 1 ||
          t.done === "1"
        )
      )
      .reduce((total, t) => total + Number(t.minutes), 0)
  );

  const completedMax = Math.max(60, ...completedValues);

  return heading(
    'Analytics',
    'Review progress, focus time, completed tasks and subject risks.'
  ) +

  '<div class="grid">' +

    // Focus Time Graph.
    '<section class="card">' +
      '<h2>Focus time · 7 days</h2>' +
      '<div class="chart">' +

        days.map((date, i) =>
          '<div class="bar" title="' + values[i] + ' minutes">' +
            '<i style="height:' +
              (values[i] > 0 ? Math.max(2, values[i] / max * 100) : 0) +
            '%"></i>' +
            '<span>' +
              date.toLocaleDateString(undefined, {weekday:'short'}) +
            '</span>' +
          '</div>'
        ).join('') +

      '</div>' +
    '</section>' +

    // Completed Tasks Graph.
    '<section class="card">' +
      '<h2>Completed tasks · 7 days</h2>' +
      '<div class="chart">' +

        days.map((date, i) =>
          '<div class="bar" title="' +
            completedValues[i] + ' completed minutes">' +

            '<i style="height:' +
              (completedValues[i] > 0
                ? Math.max(2, completedValues[i] / completedMax * 100)
                : 0) +
            '%"></i>' +

            '<span>' +
              date.toLocaleDateString(undefined, {weekday:'short'}) +
            '</span>' +

          '</div>'
        ).join('') +

      '</div>' +
    '</section>' +

    // Subject Progress.
    '<section class="card">' +
      '<h2>Subject progress</h2>' +
      progressList(d.analysis) +
    '</section>' +

  '</div>' +

  // Risk and Recommendations.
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
