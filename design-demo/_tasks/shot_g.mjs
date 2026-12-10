// G 版 PC 整页截图：node --experimental-websocket shot_g.mjs <输出目录> <index.html> <宽,高>（Chrome 需开 9377 调试端口）
import fs from 'fs';const S=process.argv[2],u='file://'+encodeURI(process.argv[3]);const w=ms=>new Promise(r=>setTimeout(r,ms));
let j;for(let i=0;i<30;i++){try{j=await(await fetch('http://127.0.0.1:9377/json')).json();if(j.length)break}catch{}await w(300)}
const ws=new WebSocket(j.find(x=>x.type=='page').webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let id=0,m={};ws.onmessage=e=>{const d=JSON.parse(e.data);m[d.id]?.(d.result)};
const c=(method,params={})=>new Promise(r=>{m[++id]=r;ws.send(JSON.stringify({id,method,params}))});const ev=async x=>(await c('Runtime.evaluate',{expression:x,returnByValue:true,awaitPromise:true})).result.value;
const [W,H]=process.argv[4].split(',').map(Number);await c('Emulation.setDeviceMetricsOverride',{width:W,height:H,deviceScaleFactor:2,mobile:false});await c('Emulation.setScrollbarsHidden',{hidden:true});await c('Page.navigate',{url:u});await w(3000);
await ev("document.documentElement.style.scrollBehavior='auto';document.querySelectorAll('img').forEach(i=>i.loading='eager')");
let h=await ev('document.documentElement.scrollHeight');for(let y=0;y<h;y+=500){await ev(`scrollTo(0,${y})`);await w(180)}
await ev("scrollTo(0,0)");await w(1500);
await ev(`(()=>{addEventListener('scroll',e=>e.stopImmediatePropagation(),true);
const s=document.createElement('style');s.textContent='.g-hd{position:absolute!important}.js .g-story{height:100vh!important}.js .g-story-in,.g-st-map,.g-eat-side,.g-stores-side{position:relative!important;top:auto!important}';document.head.append(s)})()`);await w(1500);
// スクロールで動画が再生し直すと継ぎ目が出るので play を止める
await ev("HTMLMediaElement.prototype.play=()=>Promise.resolve();0");
await ev(`Promise.all([...document.querySelectorAll('video')].map(v=>new Promise(r=>{v.pause();v.onseeked=()=>setTimeout(r,300);setTimeout(r,3000);v.currentTime=1.53})))`);
await ev("document.getAnimations().forEach(a=>{if(a.effect.getComputedTiming().iterations===Infinity)a.pause()})");
h=await ev('document.documentElement.scrollHeight');console.log('h',h,'缺图',await ev("[...document.images].filter(i=>!i.naturalWidth).length"),'区块',await ev("JSON.stringify([...document.querySelectorAll('section,.g-insta,footer')].map(e=>[e.id||e.className,Math.round(e.getBoundingClientRect().top+scrollY)]))"));let k=0;
for(let y=0;y<h;y+=H){await ev(`scrollTo(0,${y})`);await w(350);const r=await ev('scrollY');fs.writeFileSync(`${S}/z_${String(k++).padStart(2,'0')}_${Math.round(r)}.png`,Buffer.from((await c('Page.captureScreenshot')).data,'base64'))}process.exit()