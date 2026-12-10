# 比較用：丸ドットの日本地図＋六角の碗マーカー版を G_type/index_dots.html に書き出す（本番の index.html は変えない）
import sys,re
D=sys.argv[1]+'/'
old=open(D+'_archive/G_type_index_20261207_v7pre.html',encoding='utf-8').read()
dots=re.search(r'<svg class="map-dots".*?<g>(.*?)</g>',old,re.S).group(1)
at={k:(l,t) for l,t,k in re.findall(r'style="left:([\d.]+)%;top:([\d.]+)%[^>]*><button[^>]*data-area-pin="(\w+)"',old)}
A=[('tohoku','東北',1,'r'),('kanto','関東',13,'r'),('tokai','東海',1,'b'),('kansai','関西',4,'t'),('shikoku','四国',1,'b'),('kyushu','九州',2,'b')]
BOWL='<svg class="bw" viewBox="0 0 48 42" aria-hidden="true"><path d="M13.5 2h21a3 3 0 0 1 2.6 1.5l8.9 16a3 3 0 0 1 0 3l-8.9 16a3 3 0 0 1-2.6 1.5h-21a3 3 0 0 1-2.6-1.5l-8.9-16a3 3 0 0 1 0-3l8.9-16A3 3 0 0 1 13.5 2z" fill="#2B2522"/><path d="M15 6h18a2 2 0 0 1 1.8 1l7 13a2 2 0 0 1 0 2l-7 13a2 2 0 0 1-1.8 1H15a2 2 0 0 1-1.8-1l-7-13a2 2 0 0 1 0-2l7-13A2 2 0 0 1 15 6z" fill="#F94616"/></svg>'
pins=''.join(f'<button type="button" class="map-pin-btn is-{d}" data-area-pin="{k}" aria-expanded="false" aria-controls="area-{k}" style="left:{at[k][0]}%;top:{at[k][1]}%"><span class="bwl">{BOWL}<b>{n}</b><span class="sr">店</span></span><span class="nm">{j}</span></button>' for k,j,n,d in A)
MAP=f'<div class="g-jp is-dots"><svg viewBox="0 0 461 501" role="img" aria-label="店舗のあるエリアを示した日本の簡略図"><g class="g-jp-land">{dots}</g></svg>{pins}</div>'
CSS='''<style>
.is-dots .map-pin-btn,.is-dots .map-pin-btn:hover,.is-dots .map-pin-btn[aria-expanded="true"]{display:block;width:56px;height:49px;min-height:0;padding:0;color:var(--ink)}
.is-dots .map-pin-btn::before{display:none}
.is-dots .bwl{position:relative;display:grid;place-items:center;width:100%;height:100%;transition:transform .25s var(--ease)}
.g-jp.is-dots .bw{position:absolute;inset:0;width:100%;height:100%}
.is-dots .map-pin-btn b{position:relative;color:#fff;font:500 22px/1 var(--en)}
.is-dots .nm{position:absolute;padding:0 6px;background:var(--cream2);line-height:24px}
.is-dots .is-r .nm{left:calc(100% + 2px);top:50%;transform:translateY(-50%)}
.is-dots .is-b .nm{top:calc(100% + 2px);left:50%;transform:translateX(-50%)}
.is-dots .is-t .nm{bottom:calc(100% + 2px);left:50%;transform:translateX(-50%)}
.is-dots .map-pin-btn:hover .bwl,.is-dots .map-pin-btn[aria-expanded="true"] .bwl{transform:scale(1.15)}
.is-dots .map-pin-btn[aria-expanded="true"] .nm{color:#C8350B}
@media (max-width:760px){.is-dots .map-pin-btn,.is-dots .map-pin-btn:hover,.is-dots .map-pin-btn[aria-expanded="true"]{width:32px;height:28px}.g-jp.is-dots .map-pin-btn b{font-size:15px}.is-dots .nm{line-height:18px;padding:0 3px}}
</style>
'''
s=open(D+'G_type/index.html',encoding='utf-8').read()
s,n=re.subn(r'<div class="g-jp">.*?</div>',lambda m:MAP,s,count=1,flags=re.S);assert n==1 and len(at)==6
s=s.replace('</head>','<meta name="robots" content="noindex">\n'+CSS+'</head>',1)
open(D+'G_type/index_dots.html','w',encoding='utf-8').write(s);print('ok')
