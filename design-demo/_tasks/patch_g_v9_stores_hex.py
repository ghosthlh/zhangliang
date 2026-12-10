# G v9（2026-12-07）：v8 の六角タイルを大きく・少なく・淡くして密集感をなくす。店舗のあるタイルはブランドカラー
# python3 patch_g_v9_stores_hex.py <design-demo dir>   地図を直したいときも再実行できる
import sys,os,re
D=os.path.join(sys.argv[1],'G_type')
def rd(f):return open(os.path.join(D,f),encoding='utf-8').read()
def wr(f,s):open(os.path.join(D,f),'w',encoding='utf-8').write(s)
# 海岸線（経度,緯度）。主要な島だけの簡略図
HONSHU='140.91,41.53 141.46,41.43 141.40,41.15 141.42,40.80 141.55,40.53 141.80,40.30 141.85,40.0 142.0,39.70 142.07,39.54 141.93,39.30 141.88,39.05 141.65,38.88 141.55,38.65 141.50,38.48 141.56,38.29 141.35,38.41 141.08,38.36 141.02,38.22 140.93,38.05 140.93,37.85 141.04,37.55 141.02,37.20 140.95,36.95 140.79,36.75 140.65,36.50 140.60,36.30 140.67,36.02 140.87,35.73 140.60,35.64 140.43,35.45 140.40,35.22 140.30,35.12 140.10,35.08 139.90,34.91 139.76,34.96 139.83,35.15 139.80,35.32 139.95,35.45 140.10,35.58 139.98,35.67 139.82,35.63 139.77,35.50 139.67,35.42 139.66,35.28 139.73,35.23 139.65,35.14 139.58,35.29 139.35,35.31 139.16,35.24 139.12,35.10 139.08,34.90 138.98,34.70 138.85,34.60 138.75,34.75 138.80,35.0 138.88,35.10 138.65,35.12 138.52,34.96 138.34,34.86 138.22,34.60 137.90,34.65 137.60,34.67 137.30,34.64 137.02,34.58 137.30,34.74 137.05,34.79 136.97,34.70 136.86,34.80 136.85,35.02 136.72,35.03 136.62,34.88 136.55,34.72 136.67,34.57 136.88,34.46 136.88,34.28 136.62,34.22 136.35,34.12 136.22,33.95 136.0,33.70 135.93,33.55 135.77,33.44 135.50,33.56 135.36,33.70 135.17,33.90 135.07,34.03 135.15,34.20 135.10,34.29 135.27,34.38 135.43,34.53 135.42,34.68 135.20,34.67 135.0,34.64 134.75,34.76 134.45,34.74 134.15,34.62 133.95,34.57 133.90,34.45 133.65,34.47 133.40,34.42 133.15,34.36 132.95,34.28 132.65,34.22 132.50,34.35 132.30,34.30 132.20,34.10 132.12,33.82 131.85,33.98 131.55,34.0 131.25,33.93 130.93,33.95 130.86,34.10 130.90,34.32 131.10,34.41 131.40,34.43 131.65,34.66 132.05,34.90 132.35,35.10 132.62,35.30 132.63,35.43 132.95,35.53 133.30,35.58 133.40,35.46 133.65,35.52 134.0,35.54 134.25,35.55 134.60,35.64 134.90,35.66 135.23,35.78 135.32,35.65 135.27,35.54 135.48,35.50 135.75,35.50 136.0,35.64 136.07,35.75 135.97,35.92 136.12,36.18 136.32,36.38 136.60,36.62 136.75,36.85 136.68,37.12 136.75,37.33 136.95,37.41 137.32,37.53 137.27,37.36 137.0,37.22 137.04,37.08 136.98,36.88 137.06,36.79 137.25,36.76 137.42,36.92 137.70,37.04 138.0,37.16 138.25,37.19 138.55,37.37 138.70,37.60 138.85,37.83 139.10,37.97 139.40,38.15 139.47,38.42 139.62,38.70 139.80,38.90 139.88,39.15 140.03,39.40 140.05,39.72 139.95,39.87 139.74,39.86 139.71,39.99 139.98,40.05 140.0,40.22 139.94,40.42 139.87,40.60 140.02,40.75 140.25,40.78 140.32,40.95 140.27,41.13 140.35,41.25 140.62,41.18 140.65,41.0 140.73,40.85 140.85,40.89 140.89,41.0 141.0,40.88 141.18,40.88 141.28,41.10 141.17,41.27 140.95,41.21 140.80,41.14 140.80,41.32'
KYUSHU='130.97,33.94 131.0,33.72 131.22,33.60 131.60,33.68 131.74,33.53 131.65,33.38 131.50,33.30 131.65,33.25 131.90,33.26 131.98,33.0 132.05,32.78 131.80,32.60 131.68,32.42 131.55,32.20 131.47,31.92 131.47,31.70 131.35,31.40 131.15,31.46 131.07,31.27 130.85,31.12 130.67,31.0 130.74,31.20 130.82,31.40 130.74,31.66 130.58,31.65 130.55,31.42 130.63,31.20 130.45,31.24 130.22,31.27 130.32,31.50 130.32,31.72 130.20,31.85 130.20,32.05 130.35,32.15 130.55,32.40 130.65,32.55 130.60,32.75 130.50,32.92 130.42,33.08 130.25,33.18 130.15,33.03 130.22,32.90 130.36,32.80 130.32,32.64 130.17,32.61 130.13,32.76 129.95,32.75 129.78,32.57 129.78,32.75 129.65,32.95 129.72,33.10 129.57,33.27 129.72,33.42 129.85,33.53 130.02,33.46 130.18,33.58 130.36,33.62 130.45,33.80 130.65,33.91 130.85,33.90'
SHIKOKU='132.02,33.35 132.35,33.47 132.55,33.65 132.72,33.85 132.80,34.0 132.95,34.10 133.10,33.93 133.35,33.98 133.58,34.03 133.62,34.23 133.90,34.35 134.15,34.36 134.40,34.26 134.63,34.22 134.60,34.02 134.74,33.83 134.45,33.68 134.30,33.50 134.18,33.24 134.0,33.42 133.75,33.52 133.55,33.50 133.35,33.40 133.23,33.18 133.02,33.02 132.98,32.73 132.70,32.78 132.60,32.93 132.45,33.10 132.50,33.28 132.35,33.38'
AWAJI='135.0,34.59 134.95,34.35 134.93,34.26 134.72,34.22 134.82,34.38 134.90,34.50'
SADO='138.50,38.32 138.57,38.10 138.40,37.88 138.22,37.80 138.30,37.97 138.24,38.06'
HOKKAIDO='141.94,45.52 142.15,45.32 142.55,45.0 142.95,44.60 143.40,44.32 143.95,44.12 144.30,43.98 144.75,43.93 145.03,44.12 145.33,44.34 145.18,44.05 145.10,43.75 145.25,43.55 145.28,43.33 145.55,43.31 145.82,43.37 145.50,43.17 145.10,43.05 144.75,42.93 144.38,42.98 144.0,42.88 143.65,42.62 143.35,42.32 143.25,41.93 142.90,42.12 142.45,42.28 142.05,42.47 141.60,42.62 141.22,42.50 140.97,42.31 140.87,42.48 140.55,42.57 140.32,42.42 140.32,42.25 140.55,42.12 140.82,42.11 141.10,41.93 141.18,41.80 140.95,41.73 140.73,41.77 140.60,41.80 140.42,41.55 140.20,41.40 140.02,41.52 140.12,41.78 140.10,42.0 139.85,42.25 139.80,42.58 140.08,42.73 140.38,42.83 140.50,42.98 140.36,43.28 140.60,43.28 140.80,43.20 141.02,43.24 141.28,43.17 141.40,43.35 141.36,43.70 141.65,43.90 141.65,44.35 141.75,44.75 141.60,45.10 141.66,45.43'
LON0,LON1,LAT0,LAT1,K=128.8,146.2,30.0,45.8,.8
U=1000/((LON1-LON0)*K);W,H=1000,(LAT1-LAT0)*U
def xy(lo,la):return (lo-LON0)*K*U,(LAT1-la)*U
def path(p):return 'M'+'L'.join('%.0f %.0f'%xy(*map(float,q.split(','))) for q in p.split())+'Z'
TH=.45   # タイルに占める陸地の割合
# 営業中22店のおおよその位置（市区レベル）。神戸の3店は重なるため少しずらす
A=[('kanto','関東',13,(142.3,35.15),(139.98,35.87),'139.75,35.74 139.70,35.69 139.70,35.76 139.64,35.71 139.86,35.71 139.44,35.54 139.39,35.67 139.83,35.89 139.71,35.83 140.08,35.75 139.98,35.87 139.66,35.45 139.58,35.42'),
('tokai','東海',1,(137.5,33.55),(136.9,35.16),'136.90,35.16'),
('kansai','関西',4,(134.2,36.75),(135.15,34.74),'135.10,34.74 135.21,34.69 135.30,34.75 135.21,34.27'),
('tohoku','東北',1,(142.9,37.75),(140.87,38.26),'140.87,38.26'),
('kyushu','九州',2,(130.2,30.5),(130.72,32.8),'130.69,32.80 130.79,32.83'),
('shikoku','四国',1,(134.3,32.35),(134.52,34.05),'134.52,34.05')]
assert all(len(a[5].split())==a[2] for a in A)
R=22;CW,RH=1.5*R,3**.5*R   # 六角タイルの大きさ（1000幅の座標）
POLY=[[xy(*map(float,q.split(','))) for q in p.split()] for p in (HONSHU,KYUSHU,SHIKOKU,AWAJI,SADO,HOKKAIDO)]
def inside(x,y,P):
    c=False
    for (a,b),(d,e) in zip(P,P[1:]+P[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a:c=not c
    return c
def ctr(i,j):return i*CW,(j+(i%2)/2)*RH
OFF=[(x*R/4,y*R/4) for x in range(-3,4) for y in range(-3,4) if abs(x)+abs(y)<5]
cells={};isl={}
SHIFT={1:(-12,12),2:(-4,18)}   # 九州・四国を少し離して海を見せる
for i in range(int(W/CW)+2):
    for j in range(int(H/RH)+2):
        x,y=ctr(i,j)
        if sum(any(inside(x+u,y+v,P) for P in POLY) for u,v in OFF)/len(OFF)>=TH:
            cells[i,j]=None;isl[i,j]=max((0,1,2,5),key=lambda n:sum(inside(x+u,y+v,POLY[n]) for u,v in OFF))
def near(x,y):return min(((i,j) for i in range(int(x/CW)-1,int(x/CW)+3) for j in range(int(y/RH)-2,int(y/RH)+3)),key=lambda c:(ctr(*c)[0]-x)**2+(ctr(*c)[1]-y)**2)
def pos(c):(x,y),(a,b)=ctr(*c),SHIFT.get(isl[c],(0,0));return x+a,y+b
lines=pins=''
for k,n,c,l,f,ps in A:
    for p in ps.split():
        q=near(*xy(*map(float,p.split(','))));assert cells.get(q) in (None,k);cells[q]=k;isl[q]={'kyushu':1,'shikoku':2}.get(k,0)
    (x,y),(u,v)=xy(*l),pos(near(*xy(*f)));lines+=f'<path data-a="{k}" d="M{u:.0f} {v:.0f}L{x:.0f} {y:.0f}"/>'
    pins+=f'<button type="button" class="map-pin-btn" data-area-pin="{k}" aria-expanded="false" aria-controls="area-{k}" style="left:{x/W*100:.2f}%;top:{y/H*100:.2f}%">{n}<b>{c}</b><span class="sr">店</span></button>'
r_=R*.955;h_=r_*3**.5/2
def hx(c):x,y=pos(c);return f'M{x-r_:.1f} {y:.1f}l{r_/2:.1f}-{h_:.1f}h{r_:.1f}l{r_/2:.1f} {h_:.1f}-{r_/2:.1f} {h_:.1f}h-{r_:.1f}z'
land=''.join(hx(c) for c in sorted(cells) if not cells[c]);dots=''.join(f'<path data-a="{cells[c]}" d="{hx(c)}"/>' for c in sorted(cells) if cells[c])
print(len(cells),'tiles /',sum(map(bool,cells.values())),'with stores')
svg=f'<svg viewBox="0 0 {W} {H:.0f}" role="img" aria-label="六角形で描いた日本の簡略図。店舗のある場所をオレンジで示しています"><path class="g-jp-land" d="{land}"/><g class="g-jp-line">{lines}</g><g class="g-jp-dot">{dots}</g></svg>'
MAP=f'<div class="g-jp">{svg}{pins}</div>'
s=rd('index.html')
a=s.index('<section class="g-sec g-stores"');b=s.index('</section>',a);sec=s[a:b]
if 'class="g-jp"' in sec:
    sec=re.sub(r'<div class="g-jp">.*?</div>',lambda m:MAP,sec,count=1,flags=re.S)
else:
    rows=''
    for k,n,c,*_ in A:
        sub=re.search(rf'data-area="{k}">.*?g-box-sub">(.*?)</span>',sec,re.S).group(1)
        ul=re.search(rf'<ul class="area-stores slist" id="area-{k}" hidden>.*?</ul>',sec,re.S).group(0).replace(f'<span>{n}・','<span>')
        rows+=f'''
        <li class="g-ar" id="store-{k}"><button type="button" class="g-ar-btn area-btn" aria-expanded="false" aria-controls="area-{k}" data-area="{k}"><span class="g-ar-n">{n}</span><span class="g-ar-sub">{sub}</span><span class="g-ar-c"><b>{c}</b>店</span></button><div class="g-panel" data-panel="{k}">{ul}</div></li>'''
    sec=f'''<section class="g-sec g-stores" id="stores" aria-labelledby="stores-ttl">
  <div class="g-st">
    <div class="g-st-map">
      <div class="g-st-hd">
        <p class="g-en" aria-hidden="true">FIND<br>YOUR STORE</p>
        <h2 id="stores-ttl" class="g-ja">店舗情報</h2>
      </div>
      {MAP}
    </div>
    <div class="g-st-list">
      <button type="button" class="g-st-geo" data-geo>現在地から近いエリアを探す</button>
      <p class="geo-msg" role="status" data-geo-msg></p>
      <ul class="g-ars">{rows}
      </ul>
      <p class="tiny">※店舗数は営業中のみ。営業時間は店舗ごとに異なります。<br>店名を押すとGoogleマップが開きます。</p>
    </div>
  </div>
'''
s=(s[:a]+sec+s[b:]).replace('<!-- 07 STORES：プラン選択風のエリアカード -->','<!-- 07 STORES：大きな日本地図＋エリア一覧 -->')
wr('index.html',s)
j=rd('g.js');wr('g.js',j.replace("boxes=$$('.g-box-btn')","boxes=$$('.area-btn')").replace('.g-story-tx,.g-box,','.g-story-tx,'))
M='/* ==== 2026-12-07 v7 STORES ==== */';E_='/* ==== /v7 ==== */'
c=rd('g.css')
if M in c:c=c[:c.index(M)]+c[c.index(E_)+len(E_):]
hot=','.join(f'.g-st:has([data-area="{x[0]}"][aria-expanded="true"]) .g-jp-dot [data-a="{x[0]}"]' for x in A)
hov=','.join(f'.g-st:has([data-area="{x[0]}"]:hover,[data-area-pin="{x[0]}"]:hover) .g-jp-line [data-a="{x[0]}"],.g-st:has([data-area="{x[0]}"][aria-expanded="true"]) .g-jp-line [data-a="{x[0]}"]' for x in A)
c=c.rstrip()+'\n'+M+'''
.g-st{display:grid;grid-template-columns:minmax(0,880px) clamp(360px,30vw,520px);justify-content:space-between;gap:64px;align-items:start}
.g-st-map{position:sticky;top:min(var(--hd) + 24px,100vh - min(62vw,999px) - 24px)}
.g-st-hd{position:absolute;left:0;top:0;z-index:1}
.g-jp{position:relative}
.g-jp svg{display:block;width:100%;height:auto;overflow:visible}
.g-jp-land{fill:#E7E1D0}
.g-jp-line{fill:none;stroke:#8C8463;stroke-width:1.5;transition:stroke .2s}
.g-jp-line path{transition:stroke .2s}
.g-jp-dot{fill:var(--orange)}
.g-jp-dot path{transition:opacity .25s}
.g-jp .map-pin-btn{position:absolute;transform:translate(-50%,-50%);display:flex;gap:6px;min-height:44px;padding:0 8px;align-items:center;font-size:15px;font-weight:700;letter-spacing:.08em;white-space:nowrap;transition:color .2s}
.g-jp .map-pin-btn::before{content:"";position:absolute;inset:8px 0;background:var(--cream2);z-index:-1}
.g-jp .map-pin-btn{z-index:1;isolation:isolate}
.g-jp .map-pin-btn b{font:400 28px/1 var(--en);letter-spacing:0}
.g-jp .map-pin-btn:hover,.g-jp .map-pin-btn[aria-expanded="true"]{color:#C8350B}
.g-st:has(.area-btn[aria-expanded="true"]) .g-jp-dot path{opacity:.28}
'''+hot+'''{opacity:1!important}
'''+hov+'''{stroke:var(--orange)}
.g-st-geo{font-size:14px;font-weight:700;min-height:44px;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:6px}
.g-st-geo:hover{color:#C8350B}
.g-st .geo-msg{margin:0;color:#C8350B}.g-st .geo-msg:empty{display:none}
.g-ars{margin-top:16px;border-top:1px solid var(--ink)}
.g-ar{border-bottom:1px solid var(--line);scroll-margin-top:calc(var(--hd) + 16px)}
.g-ar-btn{width:100%;display:grid;grid-template-columns:64px minmax(0,1fr) auto;align-items:center;gap:16px;min-height:80px;text-align:left;transition:color .2s}
.g-ar-btn:hover,.g-ar-btn[aria-expanded="true"]{color:#C8350B}
.g-ar-n{font-size:20px;font-weight:700;letter-spacing:.08em}
.g-ar-sub{font-size:13px;line-height:1.7;color:var(--sub)}
.g-ar-c{font-size:13px;white-space:nowrap}
.g-ar-c b{font:300 40px/1 var(--en);margin-right:4px}
.g-ar .g-panel{background:none;border-radius:0;padding:0 0 24px;scroll-margin:calc(var(--hd) + 96px) 0 24px}
.g-ar .g-panel .area-stores{grid-template-columns:1fr}
.g-ar .g-panel .s-row{grid-template-columns:minmax(0,1fr) auto auto;min-height:44px;padding:8px 0}
.g-ar .g-panel .s-row>span{grid-column:2}
.g-ar .g-panel .s-map{grid-row:1;grid-column:3;color:#C8350B}
.g-ar .g-panel .s-row:hover b{color:#C8350B}
.g-st .tiny{margin-top:24px}
@media (max-width:1080px){
  .g-st{grid-template-columns:minmax(0,1fr);gap:24px}
  .g-st-map{position:relative;top:auto;max-width:720px}
}
@media (max-width:760px){
  .g-st-hd{position:static}
  .g-jp{margin-top:-72px}
  .g-jp .map-pin-btn{font-size:13px;gap:3px;padding:0 4px;letter-spacing:.02em}
  .g-jp .map-pin-btn::before{inset:12px 0}
  .g-jp .map-pin-btn b{font-size:20px}
  .g-jp-line{stroke-width:3}
  .g-ar-btn{min-height:72px;grid-template-columns:52px minmax(0,1fr) auto;gap:12px}
  .g-ar-c b{font-size:28px}
}
'''+E_+'\n'
wr('g.css',c);print('v9 ok')
