// Движок motion-графики мастерской. Чистая функция времени: draw(scene,t) → canvas. Время — секунды готового ролика.
const C={paper:'#F6F5F1',warm:'#E7E4DC',warm2:'#EFEDE6',ink:'#15161A',mut:'#4A4D55',line:'#CFCBC1',y:'#F2CB3A',gold:'#7A5C24',ok:'#17703D',red:'#A8321F'};
const cv=document.createElement('canvas');let c=cv.getContext('2d');
const IM={};let LOG='';
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const E={out:p=>1-Math.pow(1-p,3),expo:p=>p>=1?1:1-Math.pow(2,-10*p),back:p=>{const s=1.9;p-=1;return p*p*((s+1)*p+s)+1},io:p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,lin:p=>p};
const P=(t,at,d=.45,e='out')=>E[e](clamp((t-at)/d));
let BO=0; // фаза «живой линии»
function rnd(s){let x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x)}
// ── рукописная линия
function rough(pts,seed,amp=1.7){const o=[];let k=0;for(let i=0;i<pts.length-1;i++){const[a,b]=[pts[i],pts[i+1]],L=Math.hypot(b[0]-a[0],b[1]-a[1]),n=Math.max(1,Math.round(L/26));for(let j=0;j<n;j++){const u=j/n;o.push([a[0]+(b[0]-a[0])*u+(rnd(seed+k*3.1)-.5)*2*amp,a[1]+(b[1]-a[1])*u+(rnd(seed+k*7.7+9)-.5)*2*amp]);k++}}o.push(pts[pts.length-1].slice());return o}
function stroke(pts,{p=1,w=4.5,col=C.ink,fill=null,seed=1,close=false,dash=null,amp=1.7,al=1}={}){
  if(p<=0)return;const q=rough(close?[...pts,pts[0]]:pts,seed+BO*31,amp);let L=0;const D=[0];for(let i=1;i<q.length;i++){L+=Math.hypot(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]);D.push(L)}
  c.save();c.globalAlpha*=al;c.lineWidth=w;c.strokeStyle=col;c.lineCap='round';c.lineJoin='round';
  if(fill&&p>=.999||fill&&fill.al){c.beginPath();q.forEach((a,i)=>i?c.lineTo(...a):c.moveTo(...a));c.closePath();c.fillStyle=fill.col||fill;c.fill()}
  if(dash)c.setLineDash(dash);c.beginPath();const T=L*p;c.moveTo(...q[0]);for(let i=1;i<q.length;i++){if(D[i]<=T)c.lineTo(...q[i]);else{const u=(T-D[i-1])/(D[i]-D[i-1]||1);c.lineTo(q[i-1][0]+(q[i][0]-q[i-1][0])*u,q[i-1][1]+(q[i][1]-q[i-1][1])*u);break}}
  if(w>0)c.stroke();c.restore();LOG+=`s${p.toFixed(3)}${q[0]}${T|0}${BO}`}
const rr=(x,y,w,h,r=18)=>{const o=[],A=(cx,cy,a0)=>{for(let i=0;i<=4;i++){const a=a0+i*Math.PI/8;o.push([cx+r*Math.cos(a),cy+r*Math.sin(a)])}};A(x+w-r,y+r,-Math.PI/2);A(x+w-r,y+h-r,0);A(x+r,y+h-r,Math.PI/2);A(x+r,y+r,Math.PI);return o};
const ell=(x,y,rx,ry,a0=0,n=28)=>Array.from({length:n+1},(_,i)=>[x+rx*Math.cos(a0+i/n*6.283),y+ry*Math.sin(a0+i/n*6.283)]);
const curve=(a,b,m,n=16)=>Array.from({length:n+1},(_,i)=>{const u=i/n,v=1-u;return[v*v*a[0]+2*u*v*m[0]+u*u*b[0],v*v*a[1]+2*u*v*m[1]+u*u*b[1]]});
function box(x,y,w,h,o={}){stroke(rr(x,y,w,h,o.r??18),{close:true,fill:o.fill===undefined?'#FFFFFF':o.fill,...o,fill:o.fill===undefined?{col:'#FCFBF8',al:1}:o.fill&&{col:o.fill,al:1}})}
function arrow(pts,o={}){const p=o.p??1;stroke(pts,o);if(p>.92){const n=pts.length,b=pts[n-1],a=pts[Math.max(0,n-3)],g=Math.atan2(b[1]-a[1],b[0]-a[0]),s=o.head??22;for(const k of[-1,1])stroke([[b[0]-s*Math.cos(g+k*.5),b[1]-s*Math.sin(g+k*.5)],b],{...o,p:1,dash:null})}}
// ── трансформации элемента
function tr(o,t,w,h,fn){ // o:{x,y,at,fx,d,out,s,r,keys,ax,ay}
  if(t<o.at)return;let p=P(t,o.at,o.d??.45,'out'),pb=P(t,o.at,o.d??.45,'back'),dx=0,dy=0,s=o.s??1,r=o.r??0,a=1;
  switch(o.fx??'rise'){case'rise':dy=(1-p)*46;a=clamp(p*1.6);break;case'pop':s*=.55+.45*pb;a=clamp(p*2.5);break;case'L':dx=-(1-P(t,o.at,o.d??.6,'expo'))*(o.dist??700);a=1;break;case'R':dx=(1-P(t,o.at,o.d??.6,'expo'))*(o.dist??700);break;case'drop':dy=-(1-P(t,o.at,o.d??.5,'back'))*(o.dist??500);a=clamp(p*3);break;case'up':dy=(1-P(t,o.at,o.d??.6,'back'))*(o.dist??600);break;case'fade':a=p;break;case'stamp':{const q=clamp((t-o.at)/.16);s*=2.2-1.2*q*q;a=clamp(q*1.5);if(q>=1){const z=(t-o.at-.16);if(z<.25)r+=Math.sin(z*50)*.012*(1-z/.25)}break}case'none':}
  for(const k of o.keys||[]){const q=P(t,k.at,k.d??.6,k.e??'io');if(k.dx)dx+=k.dx*q;if(k.dy)dy+=k.dy*q;if(k.s!=null)s*=1+(k.s-1)*q;if(k.r)r+=k.r*q;if(k.o!=null)a*=1+(k.o-1)*q}
  if(o.sway){r+=Math.sin(Math.floor(BOT*8)/8*o.sway)*.013}
  if(o.out!=null){const q=P(t,o.out,.3,'out');a*=1-q;dy-=q*24}
  if(a<=.003)return;c.save();c.globalAlpha*=a;const ax=o.ax??.5,ay=o.ay??.5;c.translate(o.x+dx+w*ax,o.y+dy+h*ay);c.rotate(r);c.scale(s*(o.flip?-1:1),s);c.translate(-w*ax,-h*ay);
  LOG+=`|${(o.x+dx).toFixed(1)},${(o.y+dy).toFixed(1)},${s.toFixed(3)},${r.toFixed(4)},${a.toFixed(3)}`;fn(t);c.restore()}
let BOT=0;
// ── элементы
const img=(n,o)=>({at:o.at,f(t){const[W,H]=META[n],k=o.h?o.h/H:o.w/W;tr(o,t,W*k,H*k,()=>{const m=IM[n+'_'+BO];if(o.wipe){const q=P(t,o.at,o.wipe,'io');c.beginPath();c.rect(0,0,W*k*q,H*k);c.clip();LOG+=q.toFixed(3)}c.drawImage(m,0,0,W*k,H*k);LOG+=n+BO})}});
const font=(s,w)=>`${w} ${s}px Onest`;
function lay(str,s,w,maxw,ls){c.font=font(s,w);c.letterSpacing=(ls??-.015*s)+'px';const L=[];for(const para of str.split('\n')){let l=[],x=0;for(const wd of para.split(' ')){const ww=c.measureText(wd).width,sp=c.measureText(' ').width;if(l.length&&x+ww>maxw){L.push(l);l=[];x=0}l.push({t:wd,x,w:ww});x+=ww+sp}L.push(l)}return L}
// текст: hl — слова под жёлтый маркер {ss:'подстрока', at}; ats — времена слов
const txt=(str,o)=>({at:o.at,f(t){const s=o.s_??o.size??48,w=o.w??700,mw=o.mw??1e4,lh=s*(o.lh??1.14),L=lay(str,s,w,mw,o.ls),W=Math.max(...L.map(l=>{const e=l[l.length-1];return e.x+e.w})),H=L.length*lh,ox=o.al==='c'?-W/2:o.al==='r'?-W:0;
  const word=o.fx==='words'||o.ats;tr({...o,s:o.sc??1,x:o.x+ox,fx:word?'none':o.fx},t,W,H,()=>{c.font=font(s,w);c.letterSpacing=(o.ls??-.015*s)+'px';c.textBaseline='alphabetic';let i=0;
   const flat=[];L.forEach((l,li)=>{const lw=l[l.length-1].x+l[l.length-1].w,dx=o.al==='c'?(W-lw)/2:o.al==='r'?W-lw:0;l.forEach(q=>flat.push({...q,X:q.x+dx,Y:li*lh+s*.86,li}))});
   for(const h of[].concat(o.hl||[])){const hw=h.ss.split(' ');for(let k=0;k<=flat.length-hw.length;k++)if(hw.every((z,j)=>flat[k+j].t.replace(/[«».,:;!?]/g,'')===z.replace(/[«».,:;!?]/g,''))){let run=[flat[k]];const runs=[run];for(let j=1;j<hw.length;j++){if(flat[k+j].li!==run[0].li){run=[];runs.push(run)}run.push(flat[k+j])}
     runs.forEach((ru,ri)=>{const q=P(t,h.at+ri*.18,.35,'out');if(q<=0)return;const x0=ru[0].X-s*.1,e=ru[ru.length-1],x1=e.X+e.w+s*.1,y=ru[0].Y;c.fillStyle=h.col||C.y;c.beginPath();const xx=x0+(x1-x0)*q;c.moveTo(x0+rnd(k)*4,y-s*.72);c.lineTo(xx,y-s*.76);c.lineTo(xx-3,y+s*.17);c.lineTo(x0-2,y+s*.2);c.fill();LOG+='h'+q.toFixed(3)});break}}
   for(const q of flat){let a=1,dy=0;const wt=o.ats?o.ats[i]??o.ats[o.ats.length-1]:o.at+i*(o.st??.07);if(word){const p=P(t,wt,.3,'out');a=p;dy=(1-p)*s*.35}
     if(o.type){const ch=Math.floor((t-o.at)*(o.type))-q.o0;}
     if(a>0){c.save();c.globalAlpha*=a;c.fillStyle=o.col??C.ink;c.fillText(q.t,q.X,q.Y+dy);c.restore();LOG+=q.t[0]+a.toFixed(2)}i++}
   if(o.strike!=null){flat.length;const rows={};flat.forEach(q=>{(rows[q.li]??=[]).push(q)});Object.values(rows).forEach((r,k)=>{const e=r[r.length-1];stroke([[r[0].X-8,r[0].Y-s*.28],[e.X+e.w+8,r[0].Y-s*.34]],{p:P(t,o.strike+k*.15,.3),w:Math.max(5,s*.09),col:o.scol??C.red,seed:77+k})})}
  })}});
const type=(str,o)=>({at:o.at,f(t){if(t<o.at)return;const n=Math.floor((t-o.at)*(o.cps??28));const s=o.size??40;c.save();c.font=font(s,o.w??500);c.letterSpacing=(-.01*s)+'px';c.fillStyle=o.col??C.ink;const L=lay(str,s,o.w??500,o.mw??1e4);let k=0;L.forEach((l,li)=>l.forEach(q=>{const v=q.t.slice(0,Math.max(0,n-k));k+=q.t.length+1;if(v)c.fillText(v,o.x+q.x,o.y+s*.86+li*s*(o.lh??1.3))}));c.restore();LOG+='t'+Math.min(n,str.length)}});
const fn=(at,f)=>({at,f(t){if(t>=at)f(t)}});
const card=(o)=>({at:o.at,snd:'slide',f(t){tr({...o,s:o.sc},t,o.w,o.h,()=>{box(0,0,o.w,o.h,{fill:o.fill,seed:o.x+o.y,w:o.lw??4,col:o.lc??C.ink,r:o.rad??20});if(o.in)o.in(t)})}});
const label=(str,x,y,at,o={})=>({at,snd:'pop',f(t){const s=o.size??30,w=o.w??700;const L=lay(str,s,w,1e4);const e=L[0][L[0].length-1],W=e.x+e.w+s*1.1,H=s*1.75;tr({x:o.al==='c'?x-W/2:x,y,at,fx:o.fx??'pop',out:o.out,keys:o.keys,r:o.r},t,W,H,()=>{c.fillStyle=o.bg??C.y;c.beginPath();c.roundRect(0,0,W,H,o.rad??10);c.fill();c.font=font(s,w);c.letterSpacing=(-.015*s)+'px';c.fillStyle=o.col??C.ink;c.fillText(str,s*.55,H/2+s*.35);LOG+=str})}});
const check=(x,y,s,at,o={})=>fn(at,t=>stroke([[x,y+s*.5],[x+s*.38,y+s*.88],[x+s,y]],{p:P(t,at,.28),w:o.w??9,col:o.col??C.ok,seed:3}));
const cross=(x,y,s,at,o={})=>fn(at,t=>{stroke([[x,y],[x+s,y+s]],{p:P(t,at,.18),w:o.w??9,col:o.col??C.red,seed:4});stroke([[x+s,y],[x,y+s]],{p:P(t,at+.14,.18),w:o.w??9,col:o.col??C.red,seed:5})});
const arr=(pts,at,o={})=>fn(at,t=>{if(o.out&&t>o.out)return;arrow(pts,{p:P(t,at,o.d??.45,'io'),w:o.w??5,col:o.col??C.ink,seed:o.seed??11,dash:o.dash,head:o.head})});
const lin=(pts,at,o={})=>fn(at,t=>stroke(pts,{p:P(t,at,o.d??.45,'io'),w:o.w??5,col:o.col??C.ink,seed:o.seed??12,dash:o.dash,close:o.close,fill:o.fill&&{col:o.fill,al:1}}));
const stamp=(str,x,y,at,o={})=>({at,snd:'thump',off:-.14,f(t){const s=o.size??64;const L=lay(str,s,800,1e4,.04*s);const e=L[0][L[0].length-1],W=e.x+e.w+s*.9,H=s*1.6;tr({x:x-W/2,y:y-H/2,at,fx:'stamp',r:o.r??-.07,out:o.out},t,W,H,()=>{stroke(rr(0,0,W,H,12),{close:true,w:7,col:o.col??C.red,seed:21,fill:o.bg===null?null:{col:o.bg||C.paper,al:1}});c.font=font(s,800);c.letterSpacing=.04*s+'px';c.fillStyle=o.col??C.red;c.fillText(str,s*.45,H/2+s*.35);LOG+=str})}});
const count=(a,b,x,y,at,d,o={})=>fn(at,t=>{const v=Math.round(a+(b-a)*P(t,at,d,'out'));const s=o.size??200;c.font=font(s,800);c.letterSpacing=-.04*s+'px';c.fillStyle=o.col??C.ink;c.textAlign=o.al??'left';c.fillText((o.pre||'')+v.toLocaleString('ru-RU')+(o.suf||''),x,y);c.textAlign='left';LOG+='n'+v});
// лист бумаги со строками
const sheet=(x,y,w,h,at,o={})=>({at,f(t){tr({x,y,at,fx:o.fx??'pop',keys:o.keys,out:o.out,r:o.r},t,w,h,()=>{if(o.zig){const n=8,pts=[[0,0],[w,0],[w,h]];for(let i=1;i<=n*2;i++)pts.push([w-w*i/(n*2),h-(i%2?20:0)]);stroke(pts,{close:true,fill:{col:'#FCFBF8',al:1},w:4.5,seed:x+3,amp:1})}else box(0,0,w,h,{r:6,seed:x+3});if(o.in)o.in(t)})}});
const rows=(x,y,w,n,gap,at,o={})=>fn(at,t=>{for(let i=0;i<n;i++)stroke([[x,y+i*gap],[x+w*(i===n-1?.6:.86+rnd(i+x)*.14),y+i*gap]],{p:P(t,at+i*(o.st??.12),.25),w:o.w??5,col:o.col??C.line,seed:40+i,amp:1})});
// слайд Саши целиком, с проявлением частей: parts [{x0,y0,x1,y1,at}] в координатах 1664×936
const slide=(n,o)=>({at:o.at,f(t){const k=o.w/1664;c.save();c.translate(o.x,o.y);c.scale(k,k);if(o.kb){const q=clamp((t-o.at)/o.kb.d);c.translate(o.kb.x*1,o.kb.y);const z=1+(o.kb.z-1)*q;c.scale(z,z);c.translate(-o.kb.x,-o.kb.y);LOG+=q.toFixed(4)}if(o.parts&&!o.noghost){const q=P(t,o.at+.15,.6);if(q>0){const g=c.globalAlpha;c.save();c.globalAlpha=g*.2*q;if(o.gy){c.beginPath();c.rect(0,o.gy,1664,936-o.gy);c.clip()}c.drawImage(IM['sl_'+n],0,0);c.restore();c.globalAlpha=g;LOG+='g'+q.toFixed(2)}}for(const p of o.parts||[{x0:0,y0:0,x1:1664,y1:936,at:o.at}]){const q=P(t,p.at,p.d??.45,p.e??'out');if(q<=0)continue;c.save();c.globalAlpha*=clamp(q*1.4);const dx=(p.dx??0)*(1-q),dy=(p.dy??26)*(1-q);c.beginPath();c.rect(p.x0+dx,p.y0+dy,(p.x1-p.x0)*(p.wipe?q:1),p.y1-p.y0);c.clip();c.drawImage(IM['sl_'+n],dx,dy);c.restore();LOG+='p'+q.toFixed(3)}for(const e of o.over||[])if(t>=e.at)e.f(t);c.restore()}});
const patch=(x,y,w,h,at=0)=>fn(at,()=>{c.fillStyle=C.paper;c.fillRect(x,y,w,h);LOG+='P'});
function head(sc){if(sc.nohead)return;c.save();c.font=font(24,700);c.letterSpacing='-0.2px';c.fillStyle=C.gold;const n=String(sc.ch).padStart(2,'0');if(sc.ch>0&&sc.ch<12){c.fillText(n,64,66);c.fillStyle=C.mut;c.font=font(24,500);c.fillText(CH[sc.ch],104,66)}c.restore()}
const DIM={S:[1200,1080],I:[1920,1080],O:[1920,1080]};
function draw(sc,t){const[W,H]=sc.dim||DIM[sc.L];const al=sc.L==='O';const HH=al?H*2:H;if(cv.width!==W||cv.height!==HH){cv.width=W;cv.height=HH}LOG='';BOT=t;BO=sc.still?0:Math.floor(t*6)%3;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';
 if(al)c.clearRect(0,0,W,HH);else{c.fillStyle=sc.bg||C.paper;c.fillRect(0,0,W,H)}
 if(al){c.save();c.beginPath();c.rect(0,0,W,H);c.clip()}
 if(!al&&sc.L==='S'){c.fillStyle=C.line;c.fillRect(W-3,0,3,H)}
 if(!al)head(sc);
 for(const e of sc.els)if(t>=e.at)e.f(t);
 if(al){c.restore();const t2=document.createElement('canvas');t2.width=W;t2.height=H;const k=t2.getContext('2d');k.drawImage(cv,0,0,W,H,0,0,W,H);k.globalCompositeOperation='source-in';k.fillStyle='#fff';k.fillRect(0,0,W,H);c.fillStyle='#000';c.fillRect(0,H,W,H);c.drawImage(t2,0,H);c.globalCompositeOperation='destination-over';c.fillStyle='#E7E4DC';c.fillRect(0,0,W,H);c.globalCompositeOperation='source-over'}
 return LOG}
async function boot(){const J=[];for(const n in META)for(let v=0;v<3;v++)J.push([n+'_'+v,`sp/${n}_${v}.png`]);for(const s of SL)J.push(['sl_'+s,`sl/${s}.jpg`]);await Promise.all(J.map(([k,u])=>new Promise((r,j)=>{const i=new Image();i.onload=r;i.onerror=()=>j(u);i.src=u;IM[k]=i})));await Promise.all([400,500,600,700,800].map(w=>document.fonts.load(`${w} 40px Onest`,'Аa1')));await document.fonts.ready}
