(function(){
  var hdr=document.querySelector('.hdr');
  function onScroll(){ if(hdr) hdr.classList.toggle('is-solid', window.scrollY>40); }
  window.addEventListener('scroll',onScroll,{passive:true}); onScroll();
  var mb=document.querySelector('.menu-btn'), nav=document.querySelector('.nav');
  if(mb&&nav) mb.addEventListener('click',function(){ var o=nav.classList.toggle('is-open'); mb.setAttribute('aria-expanded',o); });
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-in');io.unobserve(e.target);}})},{rootMargin:'0px 0px -8% 0px'});
  document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});
  // hero slideshow
  var slides=document.querySelectorAll('.hero-slides img'), dots=document.querySelectorAll('.hero-dots button'), cur=0, t;
  function go(i){ if(!slides.length) return; slides[cur].classList.remove('is-on'); dots[cur]&&dots[cur].classList.remove('is-on'); cur=(i+slides.length)%slides.length; slides[cur].classList.add('is-on'); dots[cur]&&dots[cur].classList.add('is-on'); }
  function auto(){ clearInterval(t); t=setInterval(function(){go(cur+1)},5200); }
  dots.forEach(function(d,i){ d.addEventListener('click',function(){go(i);auto();}); });
  if(slides.length>1 && !matchMedia('(prefers-reduced-motion: reduce)').matches) auto();
  // rail controls
  var rail=document.querySelector('[data-rail]');
  document.querySelectorAll('[data-rail-btn]').forEach(function(b){ b.addEventListener('click',function(){ rail.scrollBy({left:(+b.dataset.railBtn)*rail.clientWidth*.6,behavior:'smooth'}); }); });
  document.querySelectorAll('[data-wip]').forEach(function(a){ a.addEventListener('click',function(e){e.preventDefault();}); });
  if(location.hash==='#static'){ document.documentElement.classList.add('static'); document.querySelectorAll('.rv').forEach(function(el){el.classList.add('is-in')}); clearInterval(t); }
})();
