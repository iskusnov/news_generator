import sys;sys.path.insert(0,'../../../pipeline');from shorts_dens import *
l=L(); t=l.t
s='s06_monolit_v_agenta'
i=l.cut(s,t(s,'Мы',13))
l.S[s]['scenes'][i]={'kind':'stage','at':l.S[s]['scenes'][i]['at'],'out':l.S[s]['scenes'][i]['out'],'actors':[
 A('ic',i='archive',c='a',t='Legacy большое и неподъёмное',z=160,x=CX,y=200,at=t(s,'Legacy'),bob=6),
 A('pill',t='сначала — с ИИшками',x=CX,y=450,at=t(s,'сначала'),enter='up')]}
i=l.cut(s,t(s,'Это',33))
l.S[s]['scenes'][i+1]={'kind':'stage','at':l.S[s]['scenes'][i+1]['at'],'out':l.S[s]['scenes'][i+1]['out'],'actors':[
 A('ic',i='file-text',c='a',t='через спецификацию',z=160,x=CX,y=200,at=t(s,'через'),enter='pop',bob=6),
 A('tx',t='делается очень хорошо',sz=64,c='g',x=CX,y=450,at=t(s,'хорошо,'),enter='pop')]}
k=[j for j,x in enumerate(l.S[s]['scenes']) if x['kind']=='steps'][0]
l.add(s,k,I('мелкие части, не связанные','split',t(s,'мелкие')))
s='s07_kognitivnaya_nagruzka'
i=l.cut(s,t(s,'Нам',16.5))
l.S[s]['scenes'][i]={'kind':'stage','at':l.S[s]['scenes'][i]['at'],'out':l.S[s]['scenes'][i]['out'],'actors':[
 A('tx',t='тренд обратный',sz=96,c='a',x=CX,y=150,at=t(s,'тренд'),enter='pop'),
 A('pill',t='с ИИ включаемся плотнее',x=CX,y=400,at=t(s,'плотнее.'),enter='up')]}
k=[j for j,x in enumerate(l.S[s]['scenes']) if x['kind']=='stage' and any(e.get('t')=='паттерн SOLID' for e in x['actors'])][0]
l.add(s,k,A('card',i='split',t='как разделить функционал',x=270,y=510,at=t(s,'разделить...'),enter='up'))
l.setpos(s,k,'как назвать метод',y=130); l.setpos(s,k,'переменную',y=250); l.setpos(s,k,'паттерн SOLID',y=380)
s='s08_kod_ne_chitaem'
l.add(s,3,A('pill',t='на конференции показывали',c='w',x=CX,y=60,at=t(s,'конференции,'),enter='drop'))
s='s09_zoom_s_zakazchikom'
s10='s10_freymvork_za_12_chasov'
l.add(s10,3,A('pill',t='более-менее работает',c='g',x=CX,y=230,at=t(s10,'работает',36),enter='up'))
l.save()
l=L()
sc=l.S['s08_kod_ne_chitaem']['scenes'][1]
for e,tt in zip(sc['actors'],[5.6,5.95,6.5,6.85]): e['at']=tt
sc=l.S['s03_chto_nuzhno_bylo_zakazchiku']['scenes'][1]
sc['items'][0]['at']=3.05; sc['items'][1]['at']=3.6
l.save()
