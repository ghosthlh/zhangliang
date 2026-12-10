/* H案：スクロール連動 */
(function(){
  var d=document,$=function(s){return d.querySelector(s)},$$=function(s){return [].slice.call(d.querySelectorAll(s))};
  var SP=matchMedia('(max-width:760px)'),RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var clamp=function(v,a,b){return Math.max(a,Math.min(b,v))};
  /* hero video pause */
  var v=$('.h-video'),vb=$('[data-vbtn]');
  if(v&&vb){ if(RM){v.pause();vb.classList.add('is-paused')} vb.addEventListener('click',function(){ if(v.paused){v.play();vb.classList.remove('is-paused');vb.setAttribute('aria-label','動画を一時停止')}else{v.pause();vb.classList.add('is-paused');vb.setAttribute('aria-label','動画を再生')} }); }
  /* soup */
  var pin=$('[data-hpin]'),view=$('[data-hview]'),track=$('[data-htrack]'),boxes=$$('.h-sbox'),cnt=$('[data-hcount]'),bar=$('[data-hprog]'),stk=$('.h-soup-sticky'),stop=0,dist=0;
  function sizeSoup(){ if(!pin)return; if(SP.matches){pin.style.height='';track.style.transform='';dist=0;return}
    dist=Math.max(0,track.scrollWidth-view.clientWidth); pin.style.height=(dist+stk.offsetHeight)+'px'; stop=parseFloat(getComputedStyle(stk).top)||0; }
  function soup(){ if(!pin)return; var r=pin.getBoundingClientRect(),p;
    if(!SP.matches){ p=clamp((stop-r.top)/Math.max(1,dist),0,1); track.style.transform='translate3d('+(-p*dist).toFixed(1)+'px,0,0)'; }
    else { p=view.scrollLeft/Math.max(1,view.scrollWidth-view.clientWidth); }
    var n=Math.round(clamp(p,0,1)*(boxes.length-1));
    if(cnt)cnt.textContent=('0'+(n+1)).slice(-2); if(bar)bar.style.transform='scaleX('+(SP.matches?(n+1)/boxes.length:Math.max(p,1/boxes.length))+')'; }
  if(view)view.addEventListener('scroll',soup,{passive:true});
  /* カード：押すとひらく（もう一度・外側・Esc で閉じる） */
  function openBox(t){boxes.forEach(function(b){var o=b===t;b.classList.toggle('is-open',o);b.querySelector('.h-smore').setAttribute('aria-expanded',o);b.querySelector('.h-smore span').textContent=o?'とじる':'くわしく'})}
  d.addEventListener('click',function(e){var b=e.target.closest('.h-sbox');openBox(b&&!b.classList.contains('is-open')?b:null)});
  d.addEventListener('keydown',function(e){if(e.key==='Escape')openBox(null)});
  /* キーボード操作：フォーカスしたカードまで送る */
  boxes.forEach(function(b,i){b.querySelector('.h-smore').addEventListener('focus',function(){if(SP.matches||!this.matches(':focus-visible'))return;view.scrollLeft=0;scrollTo({top:pin.getBoundingClientRect().top+scrollY-stop+dist*i/(boxes.length-1)})})});
  /* ingredients */
  var stage=$('[data-hing]'),rows=$$('.h-row'),bowl=$('[data-hbowl]');
  function ing(){ if(!stage)return; var r=stage.getBoundingClientRect(); if(r.bottom<0||r.top>innerHeight)return;
    var c=(r.top+r.height/2-innerHeight/2)/innerHeight; // 1 → -1
    rows.forEach(function(row,i){row.style.transform='translate3d('+(c*(i%2?1:-1)*220).toFixed(1)+'px,0,0)'});
    if(bowl){bowl.style.setProperty('--bs',(1-Math.min(.18,Math.abs(c)*.22)).toFixed(3));bowl.style.setProperty('--br',(c*-10).toFixed(2)+'deg')} }
  /* story */
  var st=$('[data-hstory]'),steps=$$('.h-step'),cards=$$('.h-card'),dots=$$('.h-dots i'),cur=-1;
  function story(){ if(!st)return; var r=st.getBoundingClientRect(),p=clamp(-r.top/Math.max(1,st.offsetHeight-innerHeight),0,.999),k=Math.floor(p*steps.length);
    if(k===cur)return; cur=k;
    steps.forEach(function(s,i){s.classList.toggle('is-on',i===k);s.classList.toggle('is-past',i<k)});
    cards.forEach(function(c,i){c.classList.toggle('is-on',i<=k)});
    dots.forEach(function(o,i){o.classList.toggle('is-on',i===k)}); }
  /* gallery */
  var figs=$$('.h-g'),gal=$('[data-hgal]');
  var gio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-in');gio.unobserve(e.target)}})},{rootMargin:'0px 0px -10% 0px'});
  figs.forEach(function(f,i){f.style.transitionDelay=(i%4)*.08+'s';gio.observe(f)});
  /* news arrows */
  var nr=$('[data-hnewsrail]');
  $$('[data-hnews]').forEach(function(b){b.addEventListener('click',function(){var w=nr.firstElementChild.offsetWidth+24;nr.scrollBy({left:+b.dataset.hnews*w,behavior:'smooth'})})});
  /* loop */
  var tick=false; function frame(){tick=false;soup();ing();story()}
  function req(){if(!tick){tick=true;requestAnimationFrame(frame)}}
  addEventListener('scroll',req,{passive:true});
  addEventListener('resize',function(){sizeSoup();cur=-1;req()});
  addEventListener('load',function(){sizeSoup();req()});
  sizeSoup(); frame();
  if(location.hash==='#static'){figs.forEach(function(f){f.classList.add('is-in')})}
})();
