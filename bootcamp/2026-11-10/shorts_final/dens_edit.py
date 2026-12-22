import sys;sys.path.insert(0,'../../../pipeline');from shorts_dens import *
l=L(); t=l.t
s='s01_zachem_multiagenty'
l.split(s,t(s,'Наверное,'),A('pill',t='я бы не сказал, что здорово получается',x=CX,y=200,at=t(s,'Наверное,')+0.05,enter='drop'),A('tx',t='кажется…',sz=80,c='a',x=CX,y=400,at=t(s,'кажется,'),enter='pop'),out=t(s,'мультиагентские'))
# old scene 1 now starts later: fix its 'at'
l.add(s,[i for i,x in enumerate(l.S[s]['scenes']) if x['kind']=='stage'][-1],A('pill',t='тогда нафига мультиагентские системы?',c='w',x=CX,y=230,at=t(s,'нафига'),enter='up'))
k=[i for i,x in enumerate(l.S[s]['scenes']) if x['kind']=='stage'][-1]; l.setpos(s,k,'один агент',y=400); l.setpos(s,k,'×50',y=400)
s='s04_ne_pishi_testy'
l.split(s,t(s,'я',11),A('card',i='message-square',t='прошу модельку не писать тесты',x=CX,y=150,at=t(s,'спрошу'),enter='drop'),A('tx',t='довольно неплохо получается',sz=56,c='g',x=CX,y=380,at=t(s,'неплохо'),enter='pop'),out=t(s,'Раньше',19))
l.split(s,t(s,'Очень',30),A('ic',i='bot',t='очень любит писать тесты',z=150,x=CX,y=170,at=t(s,'любит'),bob=5),A('tx',t='жутко бесит',sz=90,c='r',x=CX,y=420,at=t(s,'бесит,'),enter='pop'),out=t(s,'Вообще',35))
s='s05_agent_nochyu'
l.add(s,2,A('pill',t='у вас тоже, может, было такое',c='w',x=CX,y=90,at=t(s,'знаю,'),enter='drop'))
s='s06_chto_takoe_guardrail'
l.split(s,t(s,'Вот',23),A('tx',t='как я у себя использую',sz=64,c='a',x=CX,y=150,at=t(s,'Вот',23)+0.05,enter='pop'),A('card',i='file-text',t='небольшие инструкции для агентов',x=CX,y=360,at=t(s,'инструкции'),enter='up'),out=t(s,'Я',32))
s='s09_eskalaciya_v_telegram'
sc=l.S[s]['scenes']; k=[i for i,x in enumerate(sc) if x['kind']=='steps'][0]
l.add(s,k,I('ответ в MCP — не пришёл','hourglass',t(s,'придет')))
sc[k]['items'].sort(key=lambda e:e['at'])
s='s10_na_chto_tratit_dengi'
l.split(s,t(s,'И',21.5),A('tx',t='единственное',sz=96,c='a',x=CX,y=160,at=t(s,'единственное,',21),enter='pop'),A('pill',t='на что реально стоит тратить деньги',x=CX,y=380,at=t(s,'тратить',21),enter='up'),out=t(s,'это',29))
l.save()
l=L()
s='s02_plan_bomba'; k=5
l.setpos(s,k,'«план вообще бомба»',x=260,y=430); l.setpos(s,k,'«не очень, надо всё переделывать»',x=CX,y=540)
s='s04_ne_pishi_testy'
k=[i for i,x in enumerate(l.S[s]['scenes']) if any(e.get('t')=='раньше' for e in x.get('actors',[]))][0]
l.setpos(s,k,'раньше',x=CX,y=60); l.setpos(s,k,'постоянно писать тесты',x=CX,y=170); l.setpos(s,k,'сейчас',x=CX,y=310); l.setpos(s,k,'не писать — с первого раза',x=CX,y=420)
k=[i for i,x in enumerate(l.S[s]['scenes']) if any(e.get('t')=='жутко бесит' for e in x.get('actors',[]))][0]
l.setpos(s,k,'жутко бесит',c='a')
s='s09_eskalaciya_v_telegram'
for x in l.S[s]['scenes']:
    for e in x.get('items',[]):
        if e['t']=='ответ в MCP — не пришёл': e['t']='пока не придёт ответ в MCP'
l.save()
