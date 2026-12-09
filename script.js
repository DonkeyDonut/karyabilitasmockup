// Mobile menu
const menuBtn = document.querySelector('.menu-btn');
const nav = document.getElementById('site-nav');
if (menuBtn && nav) {
  menuBtn.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
}

// Shop category filter
document.querySelectorAll('[data-filter-group]').forEach((group) => {
  const buttons = group.querySelectorAll('button[data-filter]');
  buttons.forEach((btn) => btn.addEventListener('click', () => {
    const f = btn.dataset.filter;
    buttons.forEach((b) => b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'));
    document.querySelectorAll('[data-cat]').forEach((row) => {
      row.hidden = !(f === 'all' || row.dataset.cat === f);
    });
  }));
});

// Product gallery
const main = document.querySelector('.gallery-main');
document.querySelectorAll('.thumbs button').forEach((btn, _, all) => {
  btn.addEventListener('click', () => {
    main.src = btn.dataset.src;
    main.alt = btn.dataset.alt;
    all.forEach((b) => b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'));
  });
});

// Job filters
const loc = document.getElementById('f-loc');
const dis = document.getElementById('f-dis');
function filterJobs() {
  let n = 0;
  document.querySelectorAll('.job').forEach((job) => {
    const ok = (loc.value === 'all' || job.dataset.loc === loc.value) &&
               (dis.value === 'all' || job.dataset.dis.split(' ').includes(dis.value));
    job.hidden = !ok; if (ok) n++;
  });
  document.getElementById('job-count').textContent = n + (n === 1 ? ' open role' : ' open roles');
  document.getElementById('no-jobs').hidden = n !== 0;
}
if (loc && dis) { loc.addEventListener('change', filterJobs); dis.addEventListener('change', filterJobs); }
