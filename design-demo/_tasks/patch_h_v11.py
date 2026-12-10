# H_type v11（2026-12-07）：備份 _archive/H_type_*_20261207_v11pre.* に対して一度だけ実行
import re,numpy as np
from PIL import Image
i=Image.open('/Users/HAI/.claude/uploads/fcaace1c-3259-4152-aa78-e5c71a0d7fc7/653ed2ca-___________.png').convert('RGBA')
a=np.array(i);a[a[...,3]<40]=0;Image.fromarray(a).crop((56,82,1192,1154)).save('assets/img/photo/bowl-orange-hex.webp',quality=90,method=6)
f='H_type/index.html';h=open(f,encoding='utf8').read();assert 'v11' not in h
G=open('G_type/index.html',encoding='utf8').read()
def sub(p,r,n=1):
    global h;h,c=re.subn(p,(r if callable(r) else lambda m:r),h,flags=re.S);assert c==n,(p,c)
# 1 header：G と同じ項目・並び
sub(r'<header class="hdr">.*?</header>','''<header class="hdr"><!-- v11 -->
  <div class="wrap">
    <nav class="nav" id="gnav" aria-label="メインメニュー">
      <a href="#soup">メニュー</a><a href="#stores">店舗情報</a><a href="#story">張亮について</a><a href="#social">社会への取り組み</a><a href="#news">お知らせ</a><a class="is-sp" href="#" data-wip>お問い合わせ</a>
    </nav>
    <a class="logo" href="index.html" aria-label="張亮麻辣燙 ホーム"><img src="../assets/img/logo_jp.png" alt="張亮麻辣燙 マーラータン" width="175" height="28"></a>
    <div class="hdr-r">
      <div class="h-lang" data-lang><button type="button" aria-expanded="false" aria-controls="lang-menu" aria-label="言語を選択（現在：日本語）">JP</button>
        <ul id="lang-menu"><li><a lang="ja" aria-current="true">日本語</a></li><li><a lang="en" aria-disabled="true">English<small lang="ja">準備中</small></a></li><li><a lang="zh-CN" aria-disabled="true">中文<small lang="ja">準備中</small></a></li></ul></div>
      <a class="btn-s" href="#" data-wip>お問い合わせ</a>
    </div>
    <button class="menu-btn" type="button" aria-controls="gnav" aria-expanded="false" aria-label="メニューを開く"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
</header>''')
# 3 marquee：同じ組を2つ並べ、1組ぶんだけ動かす
def mq(m):
    s=re.findall(r'<span>.*?</span>',m[2]);s=''.join(s[:len(s)//2])
    return m[1]+('<div class="mq-set">'+s*4+'</div>')*2+'</div></div>'
sub(r'(<div class="marquee [^"]*" aria-hidden="true"><div class="track">)(.*?)</div></div>',mq,3)
# 4 soup：見出しは固定の外、カードは押してひらく
m=re.search(r' <div class="h-soup-pin" data-hpin>.*?(?=</section>)',h,re.S);s=m[0]
view=re.search(r'<div class="h-soup-view" data-hview>.*?</ol></div>',s,re.S)[0]
view,c=re.subn(r'(<h3 class="h-sname">(.*?)</h3>.*?)<div class="h-scard">',lambda k:k[1]+'<button type="button" class="h-smore" aria-expanded="false" aria-label="'+k[2]+'のくわしい説明"><span>くわしく</span><i aria-hidden="true"></i></button>\n  <div class="h-scard">',view,flags=re.S);assert c==7
h=h.replace(s,'''  <div class="h-soup-hd rv">
    <div><p class="label">SOUP</p><h2 id="sp-ttl" class="h-ttl">スープは、7つ。</h2></div>
    <p class="h-soup-side">カードを押すと、辛さと<br class="pc">おすすめがひらきます。</p>
  </div>
 <div class="h-soup-pin" data-hpin><div class="h-soup-sticky">
  '''+view+'''
  <p class="h-count" aria-hidden="true"><b data-hcount>01</b><span>/ 07</span><span class="h-prog"><i data-hprog></i></span></p>
 </div></div>
 <div class="h-soup-ft"><a class="btn is-chili" href="#" data-wip>スープと辛さの詳細へ<i>→</i></a></div>
''')
# 6 bowl
sub(r'<img class="h-bowl-cut" src="[^"]*"','<img class="h-bowl-cut" src="../assets/img/photo/bowl-orange-hex.webp"')
# 7 story
sub(r'class="h-ttl is-s">2008年','class="h-ttl">2008年')
sub(r'(<div class="h-step[^>]*>)(<p class="h-num">.*?</p>)(<h3>.*?</h3>)<p>(.*?)</p></div>',lambda m:m[1]+m[2]+'<div>'+m[3]+'<div class="h-step-b"><p>'+m[4]+'</p></div></div></div>',4)
sub(r'<div class="h-steps" aria-live="polite">','<div class="h-steps">')
# 8 map：G の地図
jp=G[G.index('<div class="g-jp">'):G.index('<div class="g-st-list">')];jp=jp[:jp.rindex('</div>')].rstrip()
jp=jp.replace('g-jp','h-jp').replace('aria-controls="area-','aria-controls="pop-')
jp=re.sub(r'aria-controls="pop-','aria-controls="area-',jp)
L=re.search(r'<ul class="acc">.*?(?=        <p class="tiny" style="margin-top:16px">※件数)',h,re.S)[0]
sub(r'<section class="sec stores h-stores".*?</section>',lambda m:'''<section class="sec stores h-stores" id="stores" aria-labelledby="sh-ttl">
  <div class="h-st">
    <div class="h-st-map">
      <div class="h-st-hd"><p class="label">SHOP</p><h2 id="sh-ttl" class="h-ttl">ちかくの<br>張亮へ。</h2></div>
      '''+jp+'''
    </div>
    <div class="h-st-list">
      <button type="button" class="btn h-st-geo" data-geo>現在地から近いエリアを探す<i aria-hidden="true">→</i></button>
      <p class="geo-msg" role="status" data-geo-msg></p>
      '''+L+'''<p class="tiny">※件数は営業中の店舗です。エリア名を押すと店舗が開き、店名を押すとGoogleマップが開きます。</p>
    </div>
  </div>
</section>''')
# 9 gallery
sub(r'    <div class="h-gal-stamp".*?</span></div>\n','')
sub(r'<figure class="h-g g10 .*?</figure>','')
open(f,'w',encoding='utf8').write(h)

f='H_type/main.js';j=open(f,encoding='utf8').read()
def r(a,b):
    global j;assert j.count(a)==1,(a,j.count(a));j=j.replace(a,b)
r("  function onScroll(){ if(hdr) hdr.classList.toggle('is-solid', window.scrollY>40); }\n  window.addEventListener('scroll',onScroll,{passive:true}); onScroll();\n","")
r("mb.setAttribute('aria-expanded',o); });","mb.setAttribute('aria-expanded',o); });\n  if(nav) nav.addEventListener('click',function(e){ if(e.target.closest('a')){nav.classList.remove('is-open');mb&&mb.setAttribute('aria-expanded',false);} });\n  var lg=document.querySelector('[data-lang]');\n  if(lg){ var lb=lg.querySelector('button'); lb.addEventListener('click',function(e){e.stopPropagation();lb.setAttribute('aria-expanded',lg.classList.toggle('is-open'))}); document.addEventListener('click',function(){lg.classList.remove('is-open');lb.setAttribute('aria-expanded',false)}); }")
r("replace('pop-','')","replace('area-','')")
r("li.classList.toggle('open',o)}","li.classList.toggle('open',o);var p=d.querySelector('.map-pin-btn[aria-controls=\"'+u.id+'\"]');if(p)p.setAttribute('aria-expanded',o)}")
open(f,'w',encoding='utf8').write(j)

f='H_type/h.js';j=open(f,encoding='utf8').read()
r("var r=pin.getBoundingClientRect(),p,on;","var r=pin.getBoundingClientRect(),p;")
r(" on=r.top<=2&&r.bottom>innerHeight*.5; }"," }")
r(" on=r.top<innerHeight*.55&&r.bottom>0; }"," }")
r("    var n=0,lim=innerWidth*(SP.matches?.5:.6);\n    boxes.forEach(function(b,i){var L=b.getBoundingClientRect().left,o=on&&L<lim;b.classList.toggle('is-open',o);if(L<lim)n=i});\n","    var n=Math.round(clamp(p,0,1)*(boxes.length-1));\n")
r("  if(view)view.addEventListener('scroll',soup,{passive:true});","""  if(view)view.addEventListener('scroll',soup,{passive:true});
  /* カード：押すとひらく（もう一度・外側・Esc で閉じる） */
  function openBox(t){boxes.forEach(function(b){var o=b===t;b.classList.toggle('is-open',o);b.querySelector('.h-smore').setAttribute('aria-expanded',o);b.querySelector('.h-smore span').textContent=o?'とじる':'くわしく'})}
  d.addEventListener('click',function(e){var b=e.target.closest('.h-sbox');openBox(b&&!b.classList.contains('is-open')?b:null)});
  d.addEventListener('keydown',function(e){if(e.key==='Escape')openBox(null)});
  /* キーボード操作：フォーカスしたカードまで送る */
  boxes.forEach(function(b,i){b.querySelector('.h-smore').addEventListener('focus',function(){if(SP.matches||!this.matches(':focus-visible'))return;view.scrollLeft=0;scrollTo({top:pin.getBoundingClientRect().top+scrollY+dist*i/(boxes.length-1)})})});""")
r("cards.forEach(function(c,i){c.classList.toggle('is-on',i<=k)});","cards.forEach(function(c,i){c.classList.toggle('is-on',i===k)});")
j=re.sub(r"  var SPD=.*?\n  function galP\(\)\{.*?\n.*?\n","",j,flags=re.S,count=1);r(";galP()}","}")
open(f,'w',encoding='utf8').write(j)
open('H_type/h.css','a',encoding='utf8').write(open('_tasks/h_v11.css',encoding='utf8').read())
