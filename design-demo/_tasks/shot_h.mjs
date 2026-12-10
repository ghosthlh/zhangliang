// H 版 PC 整页截图：node --experimental-websocket shot_h.mjs <输出目录> <index.html> <宽,高>（Chrome 需开 9377 调试端口）
import fs from 'fs';const S=process.argv[2],u='file://'+encodeURI(process.argv[3]);const w=ms=>new Promise(r=>setTimeout(r,ms));
let j;for(let i=0;i<30;i++){try{j=await(await fetch('http://127.0.0.1:9377/json')).json();if(j.length)break}catch{}await w(300)}
const ws=new WebSocket(j.find(x=>x.type=='page').webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let id=0,m={};ws.onmessage=e=>{const d=JSON.parse(e.data);m[d.id]?.(d.result)};
const c=(method,params={})=>new Promise(r=>{m[++id]=r;ws.send(JSON.stringify({id,method,params}))});const ev=async x=>(await c('Runtime.evaluate',{expression:x,returnByValue:true,awaitPromise:true})).result.value;
const [W,H]=process.argv[4].split(',').map(Number);await c('Emulation.setDeviceMetricsOverride',{width:W,height:H,deviceScaleFactor:2,mobile:false});await c('Emulation.setScrollbarsHidden',{hidden:true});await c('Page.navigate',{url:u});await w(3000);
await ev("document.documentElement.style.scrollBehavior='auto';document.querySelectorAll('img').forEach(i=>i.loading='eager')");
let h=await ev('document.documentElement.scrollHeight');for(let y=0;y<h;y+=500){await ev(`scrollTo(0,${y})`);await w(180)}
await ev("(()=>{const e=document.querySelector('[data-hing]'),r=e.getBoundingClientRect();scrollTo(0,r.top+scrollY+r.height/2-innerHeight/2)})()");await w(1500);
// 入场动画已由滚动触发；不要覆盖 .rv 的 transform，否则「炊」卡的错开会丢失
await ev(`(()=>{addEventListener('scroll',e=>e.stopImmediatePropagation(),true);
const s=document.createElement('style');s.textContent='.hdr{position:absolute!important}.h-soup-pin,.h-story-pin{height:auto!important}.h-soup-sticky,.h-st-map,.h-how-hd,.h-story-pin>*{position:relative!important;top:auto!important}.h-soup-track{transform:none!important}';document.head.append(s);
document.querySelector('[data-hcount]').textContent='01';document.querySelector('[data-hprog]').style.transform='scaleX(.143)';
document.querySelectorAll('.h-card').forEach(c=>c.classList.add('is-on'));[...document.querySelectorAll('.h-step')].forEach((e,i)=>{e.classList.toggle('is-on',i==3);e.classList.toggle('is-past',i<3)})})()`);await w(1800);
await ev(`Promise.all([...document.querySelectorAll('video')].map(v=>new Promise(r=>{v.pause();v.onseeked=()=>setTimeout(r,300);setTimeout(r,3000);v.currentTime=1.53})))`);
await ev("document.getAnimations().forEach(a=>{if(a.effect.getComputedTiming().iterations===Infinity)a.pause()})");
h=await ev('document.documentElement.scrollHeight');console.log('h',h,'缺图',await ev("[...document.images].filter(i=>!i.naturalWidth).length"),'区块',await ev("JSON.stringify([...document.querySelectorAll('section,.h-band,footer')].map(e=>[e.id||e.className,Math.round(e.getBoundingClientRect().top+scrollY)]))"));let k=0;
for(let y=0;y<h;y+=H){await ev(`scrollTo(0,${y})`);await w(350);const r=await ev('scrollY');fs.writeFileSync(`${S}/z_${String(k++).padStart(2,'0')}_${Math.round(r)}.png`,Buffer.from((await c('Page.captureScreenshot')).data,'base64'))}process.exit()