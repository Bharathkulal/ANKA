document.addEventListener('DOMContentLoaded', function () {
  const pct = Number(window.ATT_PCT || 0);
  const ctx = document.getElementById('attendanceDonut');
  if (ctx && typeof Chart !== 'undefined') {
    new Chart(ctx, {
      type: 'doughnut',
      data: {
        labels: ['Present', 'Absent'],
        datasets: [{
          data: [pct, Math.max(0, 100 - pct)],
          backgroundColor: ['#0b5ed7', '#e9eef8'],
          hoverOffset: 4,
          borderWidth: 0
        }]
      },
      options: {
        cutout: '72%',
        plugins: {legend: {display: false}, tooltip: {enabled: false}},
        responsive: false
      }
    });
    const v = document.querySelector('.attendance-value');
    if (v) v.textContent = pct + '%';
  }

  const internal = Number(window.AVG_INTERNAL || 0);
  const external = Number(window.AVG_EXTERNAL || 0);
  const mctx = document.getElementById('marksBar');
  if (mctx && typeof Chart !== 'undefined') {
    new Chart(mctx, {
      type: 'bar',
      data: {
        labels: ['Internal', 'External'],
        datasets: [{
          data: [internal, external],
          backgroundColor: ['#0b5ed7', '#7dd3fc']
        }]
      },
      options: {
        indexAxis: 'y',
        plugins: {legend: {display: false}},
        scales: {x: {beginAtZero: true, max: 100}},
        responsive: false
      }
    });
  }
});
