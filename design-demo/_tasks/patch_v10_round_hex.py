# v10（2026-12-07）：六角形をすべて張亮の器と同じ「角の丸い六角形」に統一。G は丸ドット地図＋黒フチなしの六角マーカー
import sys,re,math
D=sys.argv[1]+'/'
def rd(f):return open(D+f,encoding='utf-8').read()
def wr(f,s):open(D+f,'w',encoding='utf-8').write(s)
def hexa(y0,y1,reg=True,r=.45,n=5):   # r＝角の丸み（一辺を1とした半径）。reg＝正六角形の比率を保つ（箱は 1:0.866）
    p=[]
    for a in (240,300,0,60,120,180):
        d=1-r/math.sin(math.pi/3);cx,cy=d*math.cos(math.radians(a)),d*math.sin(math.radians(a))
        for i in range(n+1):
            b=math.radians(a-30+60*i/n);p.append((cx+r*math.cos(b),cy+r*math.sin(b)))
    X=1 if reg else max(x for x,_ in p);Y=max(y for _,y in p)
    return 'polygon('+','.join(f'{50+x/X*50:.4g}% {y0+(y/Y+1)/2*(y1-y0):.4g}%' for x,y in p)+')'
OLD={'polygon(25% 0,75% 0,100% 50%,75% 100%,25% 100%,0 50%)':hexa(0,100),hexa(0,100,False):hexa(0,100),hexa(3,97,False):hexa(6.7,93.3),'polygon(25% 3%,75% 3%,100% 50%,75% 97%,25% 97%,0 50%)':hexa(6.7,93.3)}   # 後者は正方形の箱用
for f in ('C_type/style.css','F_type/style.css','H_type/style.css','H_type/h.css','G_type/g.css'):
    s=rd(f);n=0
    for a,b in OLD.items():n+=s.count(a);s=s.replace(a,b)
    wr(f,s);print(f,n)
# --- G の地図 ---
old=rd('_archive/G_type_index_20261207_v7pre.html')
dots=re.search(r'<svg class="map-dots".*?<g>(.*?)</g>',old,re.S).group(1)
at={k:(l,t) for l,t,k in re.findall(r'style="left:([\d.]+)%;top:([\d.]+)%[^>]*><button[^>]*data-area-pin="(\w+)"',old)}
A=[('tohoku','東北',1,'r'),('kanto','関東',13,'r'),('tokai','東海',1,'b'),('kansai','関西',4,'t'),('shikoku','四国',1,'b'),('kyushu','九州',2,'b')]
pins=''.join(f'<button type="button" class="map-pin-btn is-{d}" data-area-pin="{k}" aria-expanded="false" aria-controls="area-{k}" style="left:{at[k][0]}%;top:{at[k][1]}%"><span class="g-jp-bowl"><b>{n}</b><span class="sr">店</span></span><span class="g-jp-nm">{j}</span></button>' for k,j,n,d in A)
s=rd('G_type/index.html')
s,n=re.subn(r'<div class="g-jp">.*?</div>',lambda m:f'<div class="g-jp"><svg viewBox="0 0 461 501" role="img" aria-label="店舗のあるエリアを示した日本の簡略図"><g class="g-jp-land">{dots}</g></svg>{pins}</div>',s,count=1,flags=re.S);assert n==1
wr('G_type/index.html',s)
c=rd('G_type/g.css');M='/* ==== 2026-12-07 v10 MAP ==== */';E_='/* ==== /v10 ==== */'
if M in c:c=c[:c.index(M)]+c[c.index(E_)+len(E_):]
c='\n'.join(l for l in c.split('\n') if '.g-jp-line' not in l and '.g-jp-dot' not in l)
c=c.rstrip()+'\n'+M+'''
.g-jp .map-pin-btn{display:block;width:52px;height:45px;min-height:0;padding:0}
.g-jp .map-pin-btn::before{inset:-4px;background:none}
.g-jp-bowl{display:grid;place-items:center;width:100%;height:100%;background:var(--orange);clip-path:var(--hex);transition:transform .25s var(--ease)}
.g-jp .map-pin-btn b{color:#fff;font:500 22px/1 var(--en)}
.g-jp-nm{position:absolute;padding:0 6px;background:var(--cream2);line-height:24px}
.g-jp .is-r .g-jp-nm{left:calc(100% + 4px);top:50%;transform:translateY(-50%)}
.g-jp .is-b .g-jp-nm{top:calc(100% + 4px);left:50%;transform:translateX(-50%)}
.g-jp .is-t .g-jp-nm{bottom:calc(100% + 4px);left:50%;transform:translateX(-50%)}
.g-jp .map-pin-btn:hover .g-jp-bowl,.g-jp .map-pin-btn[aria-expanded="true"] .g-jp-bowl{transform:scale(1.18)}
@media (max-width:760px){
  .g-jp .map-pin-btn{width:32px;height:28px;padding:0}
  .g-jp .map-pin-btn::before{inset:-6px -4px}
  .g-jp .map-pin-btn b{font-size:15px}
  .g-jp-nm{line-height:18px;padding:0 3px}
}
'''+E_+'\n'
wr('G_type/g.css',c);print('v10 ok')
