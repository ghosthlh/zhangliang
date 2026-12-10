# H_type v12（2026-12-07）：v11 の後に一度だけ
import re
from PIL import Image,ImageOps
i=ImageOps.exif_transpose(Image.open('../00_素材原图/05_实拍_堂食照片/照片麻辣烫/DSC01709.jpg')).convert('RGB');W,H=i.size
i.crop((0,int(H*.1),W,int(H*.1)+int(W*.6))).resize((2800,1680),Image.LANCZOS).save('assets/img/photo/table-wide.jpg',quality=82,progressive=True,optimize=True)
f='H_type/index.html';h=open(f,encoding='utf8').read();assert '<!-- v11 -->' in h
def sub(p,r,n=1):
    global h;h,c=re.subn(p,(r if callable(r) else lambda m:r),h,flags=re.S);assert c==n,(p,c)
# 1
nav=re.search(r'    <nav class="nav" id="gnav".*?</nav>\n',h,re.S)[0];h=h.replace(nav,'')
sub(r'(    <a class="logo" href="index.html" aria-label.*?</a>\n)',lambda m:m[1]+nav);h=h.replace('<!-- v11 -->','<!-- v12 -->')
# 3
def row(m):
    s=re.findall(r'<span class="h-hx">.*?</em></span>',m[2],re.S);assert len(s)==22;return m[1].replace('--dur:','--dur:calc(2*')[:-2].rstrip('"')+')">'+''.join(s)*2+'</div>'
sub(r'(<div class="h-row-tr" style="[^"]*">)(.*?)</div>',row,4)
# 4
sub(r'<section class="sec steps" id="howto".*?</section>',lambda m:(lambda s:s.replace('<div class="sec-hd rv">','<div class="h-how-hd rv">',1).replace('<ol class="step-list">','<div class="h-how-r"><ol class="step-list">',1).replace('    </div>\n  </div>\n</section>','    </div></div>\n  </div>\n</section>',1))(m[0]))
# 6
sub(r'(?=<section class="sec h-newssec")','<figure class="h-band"><img src="../assets/img/photo/table-wide.jpg" alt="テーブルに並んだ麻辣燙と小皿" loading="lazy"></figure>\n\n')
# 7
sub(r'  <div class="wrap"><a class="line-bnr rv" id="line".*?</a></div>\n','')
sub(r'(<div class="h-gal-msg rv">)<p class="label">INSTAGRAM</p>(.*?</h2>)<p>.*?</p><a class="btn".*?</a>',lambda m:m[1].replace('<div ','<div id="line" ')+m[2]+'<p>みんなの「好き」の組み合わせ。<br>LINEで、会員カードとクーポンをお届けします。</p><a class="btn is-line" href="#" data-wip><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3C6.5 3 2 6.6 2 11c0 3.9 3.5 7.2 8.3 7.9.3.1.8.2.9.5.1.3 0 .7 0 1l-.1.9c0 .3-.2 1 .9.5s6-3.5 8.2-6C21.7 14.2 22 12.7 22 11c0-4.4-4.5-8-10-8z"/></svg>LINEで友だち追加</a>')
sub(r'<figure class="h-g g[24] .*?</figure>','',2)
open(f,'w',encoding='utf8').write(h)
f='H_type/h.js';j=open(f,encoding='utf8').read()
def r(a,b):
    global j;assert j.count(a)==1,(a,j.count(a));j=j.replace(a,b)
r("pin.style.height=(dist+innerHeight)+'px'; }","pin.style.height=(dist+stk.offsetHeight)+'px'; stop=parseFloat(getComputedStyle(stk).top)||0; }")
r("bar=$('[data-hprog]'),dist=0;","bar=$('[data-hprog]'),stk=$('.h-soup-sticky'),stop=0,dist=0;")
r("p=clamp(-r.top/Math.max(1,pin.offsetHeight-innerHeight),0,1);","p=clamp((stop-r.top)/Math.max(1,dist),0,1);")
r("pin.getBoundingClientRect().top+scrollY+dist*i","pin.getBoundingClientRect().top+scrollY-stop+dist*i")
r("c.classList.toggle('is-on',i===k)","c.classList.toggle('is-on',i<=k)")
open(f,'w',encoding='utf8').write(j)
open('H_type/h.css','a',encoding='utf8').write(open('_tasks/h_v12.css',encoding='utf8').read())
