/* J_type interactions */
(function(){
var d=document,reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
var $=function(s,c){return (c||d).querySelector(s)},$$=function(s,c){return [].slice.call((c||d).querySelectorAll(s))};

/* 数字のカウントアップ */
function fmt(n){return n.toLocaleString('en-US')}
if(!reduce&&'IntersectionObserver' in window){
  var cio=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;cio.unobserve(e.target);var el=e.target,to=+el.dataset.count,t0=null;function f(t){if(!t0)t0=t;var p=Math.min(1,(t-t0)/1600);el.textContent=fmt(Math.round(to*(1-Math.pow(1-p,3))));if(p<1)requestAnimationFrame(f)}requestAnimationFrame(f)})},{threshold:.5});
  $$('[data-count]').forEach(function(el){cio.observe(el)});
}

/* 世界地図：地域を押すとその地域の都市だけ強調 */
var map=$('[data-map]'),rbtn=$$('[data-reg-btn]');
rbtn.forEach(function(b){
  function on(k){map.classList.toggle('is-filter',!!k);$$('.j-pin',map).forEach(function(p){p.classList.toggle('is-on',p.dataset.reg===k)})}
  b.addEventListener('click',function(){var was=b.getAttribute('aria-pressed')==='true';rbtn.forEach(function(x){x.setAttribute('aria-pressed','false')});if(!was)b.setAttribute('aria-pressed','true');on(was?null:b.dataset.regBtn)});
  b.addEventListener('mouseenter',function(){if(!rbtn.some(function(x){return x.getAttribute('aria-pressed')==='true'}))on(b.dataset.regBtn)});
  b.addEventListener('mouseleave',function(){if(!rbtn.some(function(x){return x.getAttribute('aria-pressed')==='true'}))on(null)});
});

/* あゆみ：縦スクロールで章が横に進む（PC のみ） */
var pin=$('[data-jpin]'),track=$('[data-jtrack]'),bar=$('[data-jbar]'),ticks=$$('[data-jticks] li'),chs=$$('.j-ch',track);
if(pin&&track){
  var mq=matchMedia('(min-width:761px)');
  var over=0;
  function layout(){
    if(!mq.matches||reduce){pin.classList.remove('is-pinned');pin.style.removeProperty('--pin-h');track.style.transform='';return}
    pin.classList.add('is-pinned');
    var wrap=track.parentNode,pad=parseFloat(getComputedStyle(wrap).paddingLeft)||0;
    over=Math.max(0,track.scrollWidth+pad*2-innerWidth);
    pin.style.setProperty('--pin-h',(innerHeight+over*1.1)+'px');move();
  }
  function move(){
    if(!pin.classList.contains('is-pinned'))return;
    var r=pin.getBoundingClientRect(),p=Math.min(1,Math.max(0,-r.top/Math.max(1,pin.offsetHeight-innerHeight)));
    track.style.transform='translate3d('+(-over*p)+'px,0,0)';
    if(bar)bar.style.width=(p*100)+'%';
    var k=Math.min(ticks.length-1,Math.floor(p*ticks.length*0.999));
    ticks.forEach(function(t,i){t.classList.toggle('is-on',i<=k)});
  }
  addEventListener('scroll',move,{passive:true});addEventListener('resize',layout);
  if(mq.addEventListener)mq.addEventListener('change',layout);
  if(d.fonts&&d.fonts.ready)d.fonts.ready.then(layout);addEventListener('load',layout);layout();
}

/* reveal */
var targets=$$('.j-head,.j-big li,.j-regs li,.j-hq-ph,.j-hq-tx,.j-bn li,.j-bpts li,.j-step,.j-fc-ph,.j-fc-list li,.j-cts li,.j-jobs li,.j-rc-ph figure,.j-jnums li');
if('IntersectionObserver' in window&&!reduce){
  targets.forEach(function(t,i){t.classList.add('j-rv')});
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var el=e.target,sib=[].indexOf.call(el.parentNode.children,el);el.style.transitionDelay=Math.min(sib,5)*90+'ms';el.classList.add('is-in');io.unobserve(el)}})},{rootMargin:'0px 0px -8% 0px'});
  targets.forEach(function(t){io.observe(t)});
}
})();
