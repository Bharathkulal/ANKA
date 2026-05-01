/* Admin Panel JS - interactions, modals, charts (uses Chart.js) */
(function(){
  window.ANKA_ADMIN = window.ANKA_ADMIN || {};

  // Sidebar toggle (uses .menu-btn from base.html)
  document.querySelectorAll('.menu-btn').forEach(function(btn){
    btn.addEventListener('click', function(){
      document.querySelector('.app')?.classList.toggle('sidebar-collapsed');
    });
  });

  // Modal helpers
  ANKA_ADMIN.openModal = function(id){
    const backdrop = document.getElementById('modalBackdrop');
    const modal = document.getElementById(id);
    if(!backdrop || !modal) return;
    backdrop.style.display = 'flex';
    modal.classList.add('open');
  };
  ANKA_ADMIN.closeModal = function(){
    const backdrop = document.getElementById('modalBackdrop');
    if(!backdrop) return;
    backdrop.style.display = 'none';
    document.querySelectorAll('.modal').forEach(m=>m.classList.remove('open'));
  };
  document.addEventListener('click', function(e){
    if(e.target && e.target.id === 'modalBackdrop') ANKA_ADMIN.closeModal();
  });

  // Simple form validation helper
  ANKA_ADMIN.validateForm = function(form){
    const required = form.querySelectorAll('[required]');
    for(const el of required){
      if(!el.value || el.value.trim()===''){
        el.focus();
        return false;
      }
    }
    return true;
  };

  // Demo charts
  function initAttendanceTrend(){
    const ctx = document.getElementById('attendanceTrend');
    if(!ctx) return;
    new Chart(ctx.getContext('2d'), {
      type:'line',
      data:{labels:['Mon','Tue','Wed','Thu','Fri','Sat'], datasets:[{label:'Attendance %',data:[78,81,83,86,84,87],backgroundColor:'rgba(79,70,229,0.08)',borderColor:getComputedStyle(document.documentElement).getPropertyValue('--primary')||'#4F46E5',fill:true,tension:0.3}]},
      options:{plugins:{legend:{display:false}},scales:{y:{beginAtZero:true,max:100}}}
    });
  }

  function initReportsCharts(){
    const bar = document.getElementById('reportsBar');
    const pie = document.getElementById('reportsPie');
    if(bar){
      new Chart(bar.getContext('2d'),{type:'bar',data:{labels:['DB','Math','Eng','CS','Chem'],datasets:[{label:'Avg Attendance',data:[85,78,92,80,76],backgroundColor:['#60A5FA','#7C3AED','#34D399','#F59E0B','#F97316']}]},options:{plugins:{legend:{display:false}},scales:{y:{beginAtZero:true,max:100}}}});
    }
    if(pie){
      new Chart(pie.getContext('2d'),{type:'pie',data:{labels:['Present','Absent','Late'],datasets:[{data:[72,22,6],backgroundColor:['#4F46E5','#F87171','#F59E0B']}]},options:{plugins:{legend:{position:'bottom'}}}});
    }
  }

  document.addEventListener('DOMContentLoaded', function(){
    initAttendanceTrend();
    initReportsCharts();
    // Wire up buttons
    document.querySelectorAll('[data-open-modal]').forEach(function(btn){
      btn.addEventListener('click', function(){ ANKA_ADMIN.openModal(btn.getAttribute('data-open-modal')); });
    });
    document.querySelectorAll('[data-close-modal]').forEach(function(btn){
      btn.addEventListener('click', function(){ ANKA_ADMIN.closeModal(); });
    });
  });

})();
