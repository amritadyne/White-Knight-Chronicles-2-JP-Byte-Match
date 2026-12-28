import sys,random,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n381; from n381 import *
nb=open(S+'/w24c.cpp').read(); wb=open(S+'/w27.cpp').read(); JN=[];JW=[]
def v(n,*ab):
  for b,x,J in ((nb,'_00bafa54',JN),(wb,'_00bb41b4',JW)):
    t=b
    for u,w in ab:
      u=u.replace('@',x); w=w.replace('@',x)
      if u not in t: print('no',n,u); return
      t=t.replace(u,w)
    J.append((t,(n,)))
F='{ ini(f, 0); }'; B='Sb@() : loc(new (*(Nt@*)0) Lc@) { init(); }'; I='setp(0, 0); setg(0, 0, 0); }'
E={'p':'this->setp(0, 0);','g':'this->setg(0, 0, 0);','6':'this->init(&this->gf, &this->gn, &this->gc, &this->pf, &this->pn, &this->pc);','ip':'this->ipf = &this->pf; this->ipn = &this->pn; this->ipc = &this->pc;','ig':'this->igf = &this->gf; this->ign = &this->gn; this->igc = &this->gc;'}
v('base')
for k in ('p','g','6','ip','ig','p g','6 p','6 g','6 p g','ip p','ig g','g p'):
  s=' '.join(E[q] for q in k.split())
  v('F '+k,(F,'{ %s ini(f, 0); }'%s)); v('S '+k,(B,B.replace('init(); }','init(); %s }'%s))); v('Q '+k,(B,B.replace('init(); }','%s init(); }'%s)))
v('I6',('void init() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc;','void init() { init(&gf, &gn, &gc, &pf, &pn, &pc);'))
for a,b,J,sy in (('nar',nb,JN,('00baf4d4','_ZN10W_00bafa54C2Ev')),('wide',wb,JW,('00bb46bc','_ZN10W_00bb41b4C2Ev'))):
  R=run(*sy,J,['-O2']); print(a,[(x[0],J[x[2]][1][0],x[1][:300] if x[0]>9000 else '') for x in R])
