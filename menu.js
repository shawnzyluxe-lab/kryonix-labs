(function () {
  var nav = document.querySelector('.nav'), tog = nav && nav.querySelector('.nav-t');
  if (!nav) return;
  var dds = nav.querySelectorAll('.dd');
  function closeDd(except) { dds.forEach(function (d) { if (d !== except) { d.classList.remove('open'); d.querySelector('.dd-t').setAttribute('aria-expanded', 'false'); } }); }
  dds.forEach(function (d) {
    var b = d.querySelector('.dd-t');
    b.addEventListener('click', function (e) { e.stopPropagation(); var o = !d.classList.contains('open'); closeDd(d); d.classList.toggle('open', o); b.setAttribute('aria-expanded', o ? 'true' : 'false'); });
  });
  function setNav(o) { if (!tog) return; nav.classList.toggle('open', o); tog.setAttribute('aria-expanded', o ? 'true' : 'false'); tog.setAttribute('aria-label', o ? 'Close menu' : 'Open menu'); }
  if (tog) tog.addEventListener('click', function (e) { e.stopPropagation(); setNav(!nav.classList.contains('open')); });
  document.addEventListener('click', function (e) { if (!nav.contains(e.target)) { closeDd(); setNav(false); } });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { closeDd(); setNav(false); } });
  nav.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { setNav(false); }); });
})();
