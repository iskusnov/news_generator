cd /home/user/m1222/mo
node -e "const s=require('./scenes.json'),e=require('./ext.json');const fs=require('fs');let l=s.filter(x=>e[x.id]&&!fs.existsSync('out/'+x.id+'.mp4')).sort((a,b)=>(b.t1-b.t0)-(a.t1-a.t0));const g=[[],[],[],[]];l.forEach((x,i)=>g[i%8<4?i%8:7-i%8].push(x.id));fs.writeFileSync('/tmp/g.txt',g.map(x=>x.join(' ')).join('\n')+'\n')"
i=0; while read -r l; do [ -n "$l" ] && (nohup node r.js render $l > /tmp/r$i.log 2>&1 &); i=$((i+1)); done < /tmp/g.txt
