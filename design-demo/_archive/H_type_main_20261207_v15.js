(function(){
  var hdr=document.querySelector('.hdr');
  var mb=document.querySelector('.menu-btn'), nav=document.querySelector('.nav');
  if(mb&&nav) mb.addEventListener('click',function(){ var o=nav.classList.toggle('is-open'); mb.setAttribute('aria-expanded',o); });
  if(nav) nav.addEventListener('click',function(e){ if(e.target.closest('a')){nav.classList.remove('is-open');mb&&mb.setAttribute('aria-expanded',false);} });
  var lg=document.querySelector('[data-lang]');
  if(lg){ var lb=lg.querySelector('button'); lb.addEventListener('click',function(e){e.stopPropagation();lb.setAttribute('aria-expanded',lg.classList.toggle('is-open'))}); document.addEventListener('click',function(){lg.classList.remove('is-open');lb.setAttribute('aria-expanded',false)}); }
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
/* 店舗：アコーディオン・地図の印・現在地 */
(function(){
  var d=document,items=[].slice.call(d.querySelectorAll('.area-item'));
  function setArea(li,o){var b=li.querySelector('.area-btn'),u=li.querySelector('.area-stores');b.setAttribute('aria-expanded',o);u.hidden=!o;li.classList.toggle('open',o);var p=d.querySelector('.map-pin-btn[aria-controls="'+u.id+'"]');if(p)p.setAttribute('aria-expanded',o)}
  items.forEach(function(li){li.querySelector('.area-btn').addEventListener('click',function(){setArea(li,this.getAttribute('aria-expanded')!=='true')})});
  function openOnly(key){var li=d.getElementById('store-'+key);if(!li)return;items.forEach(function(x){setArea(x,x===li)});return li}
  d.querySelectorAll('.map-pin-btn').forEach(function(b){b.addEventListener('click',function(){
    var key=(b.getAttribute('aria-controls')||'').replace('area-','');var li=openOnly(key);
    if(li)li.scrollIntoView({block:'center',behavior:'smooth'});
  })});
  var gb=d.querySelector('[data-geo]'),gm=d.querySelector('[data-geo-msg]'),AREAS=window.AREAS||[];
  if(gb){if(!('geolocation' in navigator)){gb.hidden=true}else gb.addEventListener('click',function(){
    gm.textContent='現在地を確認しています…';
    navigator.geolocation.getCurrentPosition(function(p){
      var la=p.coords.latitude,lo=p.coords.longitude,best=null,bd=1e9;
      AREAS.forEach(function(a){if(!a.n)return;var dx=(a.lon-lo)*Math.cos(la*Math.PI/180),dy=a.lat-la,dd=Math.sqrt(dx*dx+dy*dy)*111;if(dd<bd){bd=dd;best=a}});
      if(!best||bd>1500){gm.textContent='近くに店舗が見つかりませんでした。エリアから選んでください。';return}
      openOnly(best.key);gm.textContent='現在地から近い「'+best.name+'」エリアの店舗を開きました。';
    },function(){gm.textContent='位置情報を取得できませんでした。下のエリアから選んでください。'},{timeout:8000,maximumAge:600000})})}
})();
