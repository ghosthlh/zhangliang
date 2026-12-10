# G v6（2026-12-07）：Our Story 数字移到图片中央，滚动时图片和数字切换（PC 固定滚动，SP 进入画面后自动轮播）
# python3 patch_g_v6_story.py <design-demo dir>
import sys,os,re
D=sys.argv[1];h=os.path.join(D,'G_type/index.html');s=open(h,encoding='utf-8').read()
NEW='''<div class="g-story-ph" data-gstory>
      <img class="is-on" src="../assets/img/round2/spread.jpg" alt="テーブルいっぱいに並ぶ麻辣燙と小皿" loading="lazy">
      <img src="../assets/img/clean/store-wash.jpg" alt="明るい店内" loading="lazy">
      <img src="../assets/img/brandbook/store-tokyo.jpg" alt="日本の店舗" loading="lazy">
      <div class="g-story-num" aria-hidden="true">
        <p class="is-on"><small>世界の店舗</small><b>6,000<i>+</i></b></p>
        <p><small>国・地域で展開</small><b>20<i>+</i></b></p>
        <p><small>日本の店舗</small><b>22</b></p>
      </div>
      <ol class="g-story-dots" aria-hidden="true"><li class="is-on"></li><li></li><li></li></ol>
    </div>'''
if 'data-gstory' not in s:
    s,n=re.subn(r'<div class="g-story-ph">.*?</div>',NEW,s,count=1,flags=re.S);assert n==1
JS='''<script id="g-story-js">(function(){var ph=document.querySelector('[data-gstory]');if(!ph)return;var sec=ph.closest('.g-story'),L=[ph.querySelectorAll('img'),ph.querySelectorAll('.g-story-num p'),ph.querySelectorAll('.g-story-dots li')],cur=0,mq=matchMedia('(min-width:1081px)'),t=null;
function set(k){if(k===cur)return;cur=k;L.forEach(function(a){[].forEach.call(a,function(e,i){e.classList.toggle('is-on',i===k)})})}
function onS(){if(!mq.matches)return;var r=sec.getBoundingClientRect(),p=Math.min(.999,Math.max(0,-r.top/Math.max(1,sec.offsetHeight-innerHeight)));set(Math.floor(p*3))}
addEventListener('scroll',onS,{passive:true});addEventListener('resize',onS);onS();
if('IntersectionObserver' in window)new IntersectionObserver(function(e){clearInterval(t);if(e[0].isIntersecting&&!mq.matches)t=setInterval(function(){set((cur+1)%3)},2600)}).observe(ph);})();</script>
'''
if 'id="g-story-js"' not in s: s=s.replace('</body>',JS+'</body>',1)
open(h,'w',encoding='utf-8').write(s)
M='/* ==== 2026-12-07 v6 Our Story ==== */'
cp=os.path.join(D,'G_type/g.css');c=open(cp,encoding='utf-8').read()
if M in c:c=c[:c.index(M)].rstrip()+'\n'
c=c.rstrip()+'\n\n'+M+'''
.g-story-ph{position:relative}
.g-story-ph>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.06);transition:opacity .9s var(--ease),transform 1.6s var(--ease)}
.g-story-ph>img.is-on{opacity:1;transform:none}
.g-story-num{position:absolute;inset:0;z-index:1;display:grid;place-items:center;background:radial-gradient(circle at 50% 50%,rgba(30,18,10,.58),rgba(30,18,10,.22) 75%)}
.g-story-num p{grid-area:1/1;text-align:center;color:#fff;opacity:0;transform:translateY(24px);transition:opacity .6s var(--ease),transform .6s var(--ease)}
.g-story-num p.is-on{opacity:1;transform:none}
.g-story-num small{display:block;font-size:var(--fs-20);font-weight:700;letter-spacing:.16em;margin-bottom:16px}
.g-story-num b{display:inline-flex;align-items:flex-start;font:300 var(--fs-display)/1 var(--en);letter-spacing:.01em;text-shadow:0 4px 24px rgba(0,0,0,.25)}
.g-story-num i{font-style:normal;font-size:var(--fs-h2);color:#FFB89A;margin:8px 0 0 4px}
.g-story-dots{position:absolute;left:0;right:0;bottom:24px;z-index:2;display:flex;justify-content:center;gap:8px}
.g-story-dots li{width:24px;height:4px;border-radius:2px;background:rgba(255,255,255,.45);transition:background .3s,width .3s}
.g-story-dots li.is-on{width:48px;background:#fff}
/* 数字は写真の中へ：右側の数字は読み上げ用に残して非表示 */
.g-story .g-stats.is-l{position:absolute;width:1px;height:1px;margin:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media (min-width:1081px){
  .js .g-story{height:300vh;padding-top:0;padding-bottom:0}
  .js .g-story-in{position:sticky;top:0;height:100vh;padding:calc(var(--hd) + 24px) 0 24px}
  .js .g-story-ph{aspect-ratio:auto;height:calc(100vh - var(--hd) - 48px)}
}
/* ==== /v6 ==== */
'''
open(cp,'w',encoding='utf-8').write(c);print('v6 ok')
