/* K_type：世界地図・数字 */
(function(){
var d=document,reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
var $$=function(s,c){return [].slice.call((c||d).querySelectorAll(s))};
var map=d.querySelector('[data-map]');
/* 地図のピンを順番にポンと出す */
if(map){
  $$('.k-pin',map).forEach(function(p,i){p.style.transitionDelay=(i*.07)+'s'});
  if(reduce||!('IntersectionObserver' in window)){map.classList.add('is-in')}
  else{var mo=new IntersectionObserver(function(es){if(es[0].isIntersecting){map.classList.add('is-in');mo.disconnect()}},{threshold:.3});mo.observe(map)}
  setTimeout(function(){$$('.k-pin',map).forEach(function(p){p.style.transitionDelay=''})},4000);
}
/* 地域ボタン */
var rb=$$('[data-reg-btn]');
function on(k){map.classList.toggle('is-filter',!!k);$$('.k-pin',map).forEach(function(p){p.classList.toggle('is-on',p.dataset.reg===k)})}
function pressed(){return rb.some(function(x){return x.getAttribute('aria-pressed')==='true'})}
rb.forEach(function(b){
  b.addEventListener('click',function(){var was=b.getAttribute('aria-pressed')==='true';rb.forEach(function(x){x.setAttribute('aria-pressed','false')});if(!was)b.setAttribute('aria-pressed','true');on(was?null:b.dataset.regBtn)});
  b.addEventListener('mouseenter',function(){if(!pressed())on(b.dataset.regBtn)});
  b.addEventListener('mouseleave',function(){if(!pressed())on(null)});
});
/* 数字のカウントアップ */
if(!reduce&&'IntersectionObserver' in window){
  var cio=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;cio.unobserve(e.target);var el=e.target,to=+el.dataset.count,t0=null;function f(t){if(!t0)t0=t;var p=Math.min(1,(t-t0)/1500);el.textContent=Math.round(to*(1-Math.pow(1-p,3))).toLocaleString('en-US');if(p<1)requestAnimationFrame(f)}requestAnimationFrame(f)})},{threshold:.5});
  $$('[data-count]').forEach(function(el){cio.observe(el)});
}
if(location.hash==='#static'&&map)map.classList.add('is-in');
})();
