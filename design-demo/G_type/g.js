/* G_type interactions */
(function(){
var d=document,root=d.documentElement;
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
var $=function(s,c){return (c||d).querySelector(s)},$$=function(s,c){return Array.prototype.slice.call((c||d).querySelectorAll(s))};

/* toast for pages in preparation */
var toast=$('[data-toast]'),tt;
$$('[data-wip]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();toast.textContent='このページは準備中です';toast.classList.add('is-on');clearTimeout(tt);tt=setTimeout(function(){toast.classList.remove('is-on')},1800)})});

/* header: solid after hero, hide on scroll down */
var hd=$('[data-header]'),hero=$('.g-hero'),spbar=$('.spbar'),lastY=scrollY;
function onScroll(){
  var y=scrollY,hh=hero?hero.offsetHeight-80:200;
  hd.classList.toggle('is-solid',y>hh||d.body.classList.contains('menu-open'));
  hd.classList.toggle('is-away',y>hh&&y>lastY+2&&!d.body.classList.contains('menu-open'));
  if(y<lastY-2)hd.classList.remove('is-away');
  if(spbar)spbar.classList.toggle('is-hidden',y<hh);
  lastY=y;
}
addEventListener('scroll',onScroll,{passive:true});onScroll();

/* drawer */
var burger=$('[data-menu]'),drawer=$('#g-drawer');
function setMenu(on){burger.setAttribute('aria-expanded',on);drawer.hidden=!on;d.body.classList.toggle('menu-open',on);$('[data-menu-label]').textContent=on?'メニューを閉じる':'メニューを開く';onScroll()}
burger.addEventListener('click',function(){setMenu(burger.getAttribute('aria-expanded')!=='true')});
$$('a',drawer).forEach(function(a){a.addEventListener('click',function(){setMenu(false)})});
/* language */
var lang=$('[data-lang]');
lang.querySelector('button').addEventListener('click',function(e){var o=!lang.classList.contains('is-open');lang.classList.toggle('is-open',o);this.setAttribute('aria-expanded',o);e.stopPropagation()});
d.addEventListener('click',function(){lang.classList.remove('is-open')});

/* videos: load when visible, pause toggle */
var vio=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){if(v.dataset.src&&!v.src){v.src=v.dataset.src}if(!reduce&&!v.dataset.paused){var p=v.play();if(p&&p.catch)p.catch(function(){})}}else{v.pause()}})},{rootMargin:'200px'});
$$('video[data-src]').forEach(function(v){vio.observe(v)});
$$('[data-vid-toggle]').forEach(function(b){b.addEventListener('click',function(){var v=b.parentNode.querySelector('video');if(!v)return;var paused=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',paused);b.querySelector('span').textContent=paused?'動画を再生':'動画を一時停止';if(paused){v.dataset.paused=1;v.pause()}else{delete v.dataset.paused;v.play()}})});

/* soup tabs + rail */
var rail=$('[data-rail]'),tabs=$$('.g-tab'),cards=$$('.g-soup',rail);
function cardLeft(i){return cards[i].offsetLeft-rail.firstElementChild.offsetLeft}
function setTab(i){tabs.forEach(function(t,k){t.setAttribute('aria-selected',k===i)})}
tabs.forEach(function(t,i){t.addEventListener('click',function(){setTab(i);rail.scrollTo({left:cardLeft(i),behavior:reduce?'auto':'smooth'})})});
var rt;rail.addEventListener('scroll',function(){clearTimeout(rt);rt=setTimeout(function(){var x=rail.scrollLeft,best=0,bd=1e9;cards.forEach(function(c,i){var dd=Math.abs(cardLeft(i)-x);if(dd<bd){bd=dd;best=i}});if(rail.scrollLeft+rail.clientWidth>=rail.scrollWidth-4)best=Math.max(best,cards.length-1-Math.floor(rail.clientWidth/cards[0].offsetWidth)+1);setTab(Math.min(best,cards.length-1));arrows()},80)},{passive:true});
var prev=$('[data-rail-prev]'),next=$('[data-rail-next]');
function step(){return cards[0].offsetWidth+24}
prev.addEventListener('click',function(){rail.scrollBy({left:-step(),behavior:'smooth'})});
next.addEventListener('click',function(){rail.scrollBy({left:step(),behavior:'smooth'})});
function arrows(){prev.disabled=rail.scrollLeft<4;next.disabled=rail.scrollLeft+rail.clientWidth>=rail.scrollWidth-4}
arrows();addEventListener('resize',arrows);

/* drag-to-scroll for rails on desktop */
$$('[data-rail],[data-news]').forEach(function(el){var down=false,sx=0,sl=0,moved=false;
  el.addEventListener('pointerdown',function(e){if(e.pointerType!=='mouse')return;down=true;moved=false;sx=e.clientX;sl=el.scrollLeft;el.style.scrollSnapType='none'});
  addEventListener('pointermove',function(e){if(!down)return;var dx=e.clientX-sx;if(Math.abs(dx)>4)moved=true;el.scrollLeft=sl-dx});
  addEventListener('pointerup',function(){if(!down)return;down=false;el.style.scrollSnapType=''});
  el.addEventListener('click',function(e){if(moved){e.preventDefault();e.stopPropagation()}},true);
  el.addEventListener('dragstart',function(e){e.preventDefault()});
});

/* broth reel */
var reel=$('[data-reel]'),media=$$('video,img',reel),thumbs=$$('[data-reel-to]');
thumbs.forEach(function(b){b.addEventListener('click',function(){var i=+b.dataset.reelTo;media.forEach(function(m,k){m.classList.toggle('is-on',k===i)});thumbs.forEach(function(t){t.setAttribute('aria-selected',t===b)});var v=reel.querySelector('video');if(i===0&&!v.dataset.paused){v.play()}else{v.pause()}})});

/* how-to: vertical scroll drives horizontal track (desktop) */
var pin=$('[data-hscroll]'),track=$('[data-htrack]');
var mq=matchMedia('(min-width:761px)');
function layoutPin(){
  if(!mq.matches||reduce){pin.classList.remove('is-pinned');pin.style.removeProperty('--pin-h');track.style.transform='';return}
  var over=track.scrollWidth-innerWidth;
  if(over<=0){pin.classList.remove('is-pinned');track.style.transform='';return}
  pin.classList.add('is-pinned');pin.style.setProperty('--pin-h',(innerHeight+over)+'px');movePin();
}
function movePin(){
  if(!pin.classList.contains('is-pinned'))return;
  var r=pin.getBoundingClientRect(),over=track.scrollWidth-innerWidth;
  var p=Math.min(1,Math.max(0,-r.top/(pin.offsetHeight-innerHeight)));
  track.style.transform='translate3d('+(-over*p)+'px,0,0)';
}
addEventListener('scroll',movePin,{passive:true});addEventListener('resize',layoutPin);
if(d.fonts&&d.fonts.ready)d.fonts.ready.then(layoutPin);addEventListener('load',layoutPin);layoutPin();

/* stores: area boxes + map pins */
var boxes=$$('.g-box-btn'),panels=$$('.g-panel'),pins=$$('.map-pin-btn');
function openArea(id,scroll){
  var already=false;boxes.forEach(function(b){if(b.dataset.area===id&&b.getAttribute('aria-expanded')==='true')already=true});
  boxes.forEach(function(b){b.setAttribute('aria-expanded',!already&&b.dataset.area===id)});
  pins.forEach(function(b){b.setAttribute('aria-expanded',!already&&b.dataset.areaPin===id)});
  panels.forEach(function(p){var on=!already&&p.dataset.panel===id;p.classList.toggle('is-open',on);var ul=p.querySelector('ul');if(ul)ul.hidden=!on;if(on&&scroll)p.scrollIntoView({behavior:reduce?'auto':'smooth',block:'nearest'})});
}
boxes.forEach(function(b){b.addEventListener('click',function(){openArea(b.dataset.area,true)})});
pins.forEach(function(b){b.addEventListener('click',function(){openArea(b.dataset.areaPin,true)})});
/* geolocation → nearest area (rough centres) */
var C={kanto:[35.7,139.7],tokai:[35.2,136.9],kansai:[34.7,135.3],tohoku:[38.3,140.9],kyushu:[32.8,130.7],shikoku:[34.1,134.5]};
var NM={kanto:'関東',tokai:'東海',kansai:'関西',tohoku:'東北',kyushu:'九州',shikoku:'四国'};
var geo=$('[data-geo]'),msg=$('[data-geo-msg]');
geo.addEventListener('click',function(){
  if(!navigator.geolocation){msg.textContent='この端末では現在地を取得できません。エリアから選んでください。';return}
  msg.textContent='現在地を確認しています…';
  navigator.geolocation.getCurrentPosition(function(p){var la=p.coords.latitude,lo=p.coords.longitude,best=null,bd=1e9;for(var k in C){var dd=Math.pow(C[k][0]-la,2)+Math.pow(C[k][1]-lo,2);if(dd<bd){bd=dd;best=k}}msg.textContent='いちばん近いのは「'+NM[best]+'」エリアです。';openArea(best,true)},function(){msg.textContent='現在地を取得できませんでした。エリアから選んでください。'},{timeout:8000});
});

/* news arrows */
var nr=$('[data-news]');
$('[data-news-prev]').addEventListener('click',function(){nr.scrollBy({left:-nr.firstElementChild.offsetWidth-40,behavior:'smooth'})});
$('[data-news-next]').addEventListener('click',function(){nr.scrollBy({left:nr.firstElementChild.offsetWidth+40,behavior:'smooth'})});

/* reveal */
var targets=$$('.g-head,.g-soup,.g-step,.g-story-ph,.g-story-tx,.g-box,.g-news,.g-soc,.g-fc-in,.g-price,.g-gift,.g-points li,.g-reel');
if('IntersectionObserver' in window&&!reduce){
  targets.forEach(function(t){t.classList.add('rv')});
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
  targets.forEach(function(t){io.observe(t)});
}
})();
