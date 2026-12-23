const CH={1:'Кто ведёт',2:'Не промпты, а менеджмент',3:'Три ступени',4:'Личный штаб',5:'Безопасность',6:'Причина 1: нет квитанции',7:'Причина 2: не делай работу за ИИ',8:'Реестр и три уровня контроля',9:'Как живут правила',10:'Ответы на вопросы',11:'Домашнее задание'};
const SC=[];const ERR=[];
const nz=s=>s.toLowerCase().replace(/ё/g,'е').replace(/[^а-яa-z0-9-]/g,'');
function mk(id,ch,L,a,b,f,x={}){const sn=x=>Math.round(x*25)/25,t0=sn(a+SH[ch]),t1=sn(b+SH[ch]);
  const TM=[t0+.3];const w=(ph,n=0,from=t0-1.5)=>{if(typeof ph==='number')return ph+SH[ch];const q=ph.split(' ').map(nz);const RT=x=>{TM.push(x);return x};let k=0;for(let i=0;i<FIN.length-q.length;i++){if(FIN[i].t<from)continue;if(FIN[i].t>t1+3)break;if(q.every((z,j)=>nz(FIN[i+j].w).startsWith(z))){if(k++===n)return RT(FIN[i].t)}}ERR.push(`${id}: «${ph}» #${n}`);return t0+1};
  const els=f(w,t0,t1).flat(9).filter(Boolean);const h=els.find(e=>e.h1);if(h&&L==='S')h.at=Math.min(h.at,t0+.25);const tm=[...new Set(TM.filter(x=>x>=t0&&x<=t1+1).map(x=>+x.toFixed(2)))].sort((a,b)=>a-b);const ev=els.filter(e=>e.snd).map(e=>[e.snd,+(e.at-(e.off||0)).toFixed(2)]);SC.push({id,ch,L,t0,t1,els,ev,tm,...x})}
const CAP=(id,ch,a,b,str,hl,o={})=>mk(id,ch,'O',a,b,(w,t0,t1)=>{const s=o.size??46,mw=o.mw??640;const ev=typeof hl==='string'?[{ss:hl,at:o.at?w(o.at):t0+.7}]:hl||[];
  return[{at:t0,f(t){const L=lay(str,s,700,mw);c.font=font(25,600);const W=Math.max(o.top?c.measureText(o.top).width:0,...L.map(l=>{const e=l[l.length-1];return e.x+e.w}))+80,H=L.length*s*1.18+(o.top?58:0)+52,y=440-H;const p=P(t,t0,.5,'back'),q=P(t,t1-.35,.3,'io');c.save();c.translate(56-(1-p)*60-q*900,y);c.globalAlpha=clamp(p*2);c.shadowColor='rgba(21,22,26,.22)';c.shadowBlur=26;c.shadowOffsetY=8;c.fillStyle=C.paper;c.beginPath();c.roundRect(0,0,W,H,18);c.fill();c.shadowColor='transparent';c.fillStyle=C.y;c.beginPath();c.roundRect(0,0,10,H,[18,0,0,18]);c.fill();LOG+=p.toFixed(3)+q.toFixed(3);if(o.top){c.font=font(25,600);c.letterSpacing='0px';c.fillStyle=C.gold;c.fillText(o.top,40,52)}
   txt(str,{x:40,y:(o.top?70:24),size:s,mw,lh:1.18,at:t0+.15,fx:'words',st:o.st??.06,ats:o.ats,hl:ev}).f(t);c.restore()}}]},{dim:[960,480],still:true,oy:600});
const NAME=(id,ch,a,b,n,r)=>CAP(id,ch,a,b,n,null,{top:null,size:50,sub:r});
const QC=(id,ch,a,b,str,hl,sp,o={})=>mk(id,ch,'I',a,b,(w,t0)=>{const TX=o.TX=Math.max(760,(o.x??150)+(o.h??760)*META[sp][0]/META[sp][1]+70);return[
  img(sp,{x:o.x??150,y:o.y??(1000-(o.h??760)),h:o.h??760,at:t0,fx:'up',d:.6,sway:1.6}),
  label(o.tag??'Вопрос участника',TX,300,t0+.1,{size:34}),
  txt(str,{x:TX,y:390,size:o.size??76,mw:1850-TX,lh:1.16,at:t0+.25,fx:'words',st:.08,hl:hl?[{ss:hl,at:t0+1.1}]:[]}),
  o.more?o.more(w,t0,TX):[]]});
const H1=(s,at,o={})=>({at,h1:1,f(t){let q={x:64,y:o.y??116,size:66,w:800,mw:1075,lh:1.1,at:this.at,fx:'words',...o};if(t<this.at)return;if(lay(s,q.size,800,q.mw).length>1){q.size=Math.min(q.size,57);q.y=96}txt(s,q).f(t)}});

// Пример сцены: элементы появляются на словах ведущего.
// mk('id', глава, 'S'|'I'|'O', от, до, (w,t0)=>[H1('Заголовок',t0), txt('Мысль',{x:64,y:300,size:120,w:800,at:w('слово из речи'),fx:'words'})]);
