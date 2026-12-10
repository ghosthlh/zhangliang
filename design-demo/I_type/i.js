/* I_type：数字のカウントアップ */
(function(){var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;var els=[].slice.call(document.querySelectorAll('[data-count]'));if(reduce||!('IntersectionObserver' in window))return;
function fmt(n){return n.toLocaleString('en-US')}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;io.unobserve(e.target);var el=e.target,to=+el.dataset.count,t0=null;function f(t){if(!t0)t0=t;var p=Math.min(1,(t-t0)/1400);el.textContent=fmt(Math.round(to*(1-Math.pow(1-p,3))));if(p<1)requestAnimationFrame(f)}requestAnimationFrame(f)})},{threshold:.4});
els.forEach(function(el){io.observe(el)});})();
