/* 張亮麻辣燙 L_type：開幕ローディング／FV スクロール演出／パララックス／出現／地図／店舗リスト */
(function(){
  var d=document, root=d.documentElement, $=function(s,c){return (c||d).querySelector(s)}, $$=function(s,c){return [].slice.call((c||d).querySelectorAll(s))};
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var STATIC=root.classList.contains('is-static');
  var clamp=function(v,a,b){return Math.min(b,Math.max(a,v))}, map=function(v,a,b){return clamp((v-a)/(b-a),0,1)};
  var ease=function(t){return t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2};

  /* ---- 動画の遅延読み込み ---- */
  $$('video[data-src]').forEach(function(v){
    var load=function(){if(v.dataset.src){v.src=v.dataset.src;v.removeAttribute('data-src');var p=v.play();if(p&&p.catch)p.catch(function(){})}};
    if(reduce){v.removeAttribute('autoplay');return}
    if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){load();io.disconnect()}})},{rootMargin:'200px'});io.observe(v)}else load();
  });
  var vb=$('[data-vid-toggle]');
  if(vb)vb.addEventListener('click',function(){var v=$('.l-fv video');if(!v)return;if(v.paused){v.play();vb.setAttribute('aria-pressed','false')}else{v.pause();vb.setAttribute('aria-pressed','true')}});

  /* ---- 開幕：ローディング → 見出し → ヘッダー ---- */
  var fv=$('[data-fv]'), hd=$('[data-hd]'), latest=$('[data-latest]');
  var quick=root.classList.contains('is-quick');
  var delay=(STATIC||reduce)?0:(quick?600:2600);
  setTimeout(function(){fv&&fv.classList.add('is-ready')},Math.max(0,delay-500));
  setTimeout(function(){hd&&hd.classList.add('is-shown');latest&&latest.classList.add('is-on');var l=$('#loading');if(l)l.style.display='none'},delay+(STATIC||reduce?0:900));

  /* ---- ヘッダー：下スクロールで隠れ、上で戻る ---- */
  var lastY=0;
  function onHeader(y){
    if(!hd||STATIC)return;
    if(y>innerHeight*.6&&y>lastY+4&&!hd.classList.contains('is-open'))hd.classList.add('is-hidden');
    else if(y<lastY-4||y<innerHeight*.6)hd.classList.remove('is-hidden');
    lastY=y;
  }

  /* ---- FV：大見出し → 動画がせり上がって全画面 → コピー2段 ---- */
  var fvVid=$('[data-fv-video]'), fvTtl=$('[data-fv-title]'), shade=$('[data-fv-shade]'), sc=$('[data-fv-scroll]');
  var c1=$('[data-fv-catch="1"]'), c2=$('[data-fv-catch="2"]');
  var sp=function(){return innerWidth<768};
  function show(el,o){if(!el)return;el.style.opacity=o;el.style.visibility=o>0.01?'visible':'hidden';el.style.transform='translateY('+((1-o)*16)+'px)'}
  function onFv(){
    if(!fv||STATIC||reduce)return;
    var r=fv.getBoundingClientRect(), total=fv.offsetHeight-innerHeight, p=clamp(-r.top/total,0,1);
    var a=ease(map(p,0,.28));                       // 動画せり上がり
    var y0=sp()?40:50, s0=sp()?.86:.96;
    fvVid.style.transform='translateY('+(y0*(1-a))+'vh) scale('+(s0+(1-s0)*a)+')';
    fvVid.style.borderRadius=(12*(1-a))+'px';
    fvTtl.style.opacity=1-map(p,.2,.34);
    if(sc)sc.style.opacity=1-map(p,0,.08);
    shade.style.opacity=map(p,.3,.42);
    show(c1,map(p,.36,.46)*(1-map(p,.58,.66)));
    show(c2,map(p,.7,.8));
    fv.classList.toggle('is-full',a>.98);
    if(latest&&hd.classList.contains('is-shown'))latest.classList.toggle('is-on',p<.99);
  }

  /* ---- パララックス ---- */
  var px=$$('[data-speed]'), zoom=$$('[data-zoom]');
  function onPx(){
    if(STATIC||reduce)return;
    var h=innerHeight;
    px.forEach(function(el){var r=el.parentNode.getBoundingClientRect();if(r.bottom<-200||r.top>h+200)return;var c=(r.top+r.height/2-h/2);el.style.transform='translate3d(0,'+(c*parseFloat(el.dataset.speed))+'px,0)'});
    zoom.forEach(function(el){var r=el.getBoundingClientRect();if(r.bottom<0||r.top>h)return;var t=clamp(1-(r.top+r.height)/(h+r.height),0,1);el.style.transform='scale('+(1.12-.12*t)+')'});
  }

  /* ---- SP の「お店を探す」 ---- */
  var fab=$('[data-spfab]'), st=$('#stores');
  function onFab(y){if(!fab)return;var past=fv?y>fv.offsetHeight-innerHeight*.5:y>400;var r=st?st.getBoundingClientRect():null;var inSt=r&&r.top<innerHeight&&r.bottom>0;fab.classList.toggle('is-on',past&&!inSt)}

  var ticking=false;
  function frame(){var y=scrollY;onHeader(y);onFv();onPx();onFab(y);ticking=false}
  addEventListener('scroll',function(){if(!ticking){ticking=true;requestAnimationFrame(frame)}},{passive:true});
  addEventListener('resize',frame);frame();

  /* ---- 出現・カウントアップ ---- */
  $$('.l-sts,.l-soups,.l-steps,.l-socs,.l-big,.l-cts,.l-bn').forEach(function(g){$$('[data-rv]',g).forEach(function(el,i){el.style.setProperty('--rd',(i*0.08)+'s')})});
  $$('.l-pin').forEach(function(el,i){el.style.setProperty('--i',i)});
  $$('[data-years] li').forEach(function(el,i){el.style.setProperty('--i',i)});
  function count(el){
    var to=parseInt(el.dataset.count,10);if(!to||reduce||STATIC)return;var t0=null,dur=1600;
    function step(t){if(!t0)t0=t;var k=ease(Math.min(1,(t-t0)/dur));el.textContent=Math.round(to*k).toLocaleString('en-US');if(k<1)requestAnimationFrame(step)}
    requestAnimationFrame(step);
  }
  var targets=$$('[data-rv],.l-map,[data-years]');
  if('IntersectionObserver' in window&&!STATIC){
    var ro=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-in');$$('[data-count]',e.target).forEach(count);ro.unobserve(e.target)}})},{rootMargin:'0px 0px -12% 0px'});
    targets.forEach(function(el){ro.observe(el)});
  }else targets.forEach(function(el){el.classList.add('is-in')});

  /* ---- メニュー ---- */
  var mb=$('[data-menu]'), mn=$('#l-menu');
  if(mb&&mn){mb.addEventListener('click',function(){var o=mb.getAttribute('aria-expanded')!=='true';mb.setAttribute('aria-expanded',o);mn.hidden=!o;hd.classList.toggle('is-open',o)});
    $$('a',mn).forEach(function(a){a.addEventListener('click',function(){mb.setAttribute('aria-expanded','false');mn.hidden=true;hd.classList.remove('is-open')})})}

  /* ---- 世界地図：地域ピル ---- */
  var mp=$('.l-map');
  if(mp&&sp()){var hq=$('.l-pin.is-hq');if(hq)mp.scrollLeft=Math.max(0,hq.offsetLeft+mp.firstElementChild.offsetLeft-innerWidth*.62)}
  $$('[data-reg-btn]').forEach(function(b){b.addEventListener('click',function(){
    var on=b.getAttribute('aria-pressed')!=='true';
    $$('[data-reg-btn]').forEach(function(x){x.setAttribute('aria-pressed','false')});
    if(on){b.setAttribute('aria-pressed','true');mp.setAttribute('data-sel',b.dataset.regBtn)}else mp.removeAttribute('data-sel');
  })});

  /* ---- 店舗：エリアのアコーディオン＋地図ピン ---- */
  function openArea(k,scroll){
    $$('.l-ar-btn').forEach(function(b){var me=b.dataset.area===k&&b.getAttribute('aria-expanded')!=='true';b.setAttribute('aria-expanded',me);$('#area-'+b.dataset.area).hidden=!me});
    $$('[data-area-pin]').forEach(function(p){var b=$('.l-ar-btn[data-area="'+p.dataset.areaPin+'"]');p.setAttribute('aria-expanded',b.getAttribute('aria-expanded'))});
    if(scroll&&sp()){var t=$('#store-'+k);t&&t.scrollIntoView({behavior:'smooth',block:'start'})}
  }
  $$('.l-ar-btn').forEach(function(b){b.addEventListener('click',function(){openArea(b.dataset.area)})});
  $$('[data-area-pin]').forEach(function(p){p.addEventListener('click',function(){openArea(p.dataset.areaPin,true)})});

  /* ---- 準備中リンク ---- */
  var toast=$('[data-toast]'),tt;
  $$('[data-wip]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();toast.textContent='デザイン案のため、このページは準備中です';toast.classList.add('is-on');clearTimeout(tt);tt=setTimeout(function(){toast.classList.remove('is-on')},1800)})});
})();
