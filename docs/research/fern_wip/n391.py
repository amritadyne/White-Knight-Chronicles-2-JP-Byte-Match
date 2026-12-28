import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n381; from n381 import *
nb=open(S+'/w24b.cpp').read(); wb=open(S+'/w27.cpp').read(); JN=[];JW=[]
def v(n,*ab):
  for b,x,J in ((nb,'_00bafa54',JN),(wb,'_00bb41b4',JW)):
    t=b
    for u,w in ab:
      u=u.replace('@',x); w=w.replace('@',x)
      if u not in t: print('no',n,u); return
      t=t.replace(u,w)
    J.append((t,(n,)))
C='Sb@() : loc(new (*(Nt@*)0) Lc@) { init(); }'
v('base')
v('body',(C,'Sb@() { init(); loc = new (*(Nt@*)0) Lc@; }'))
v('noinit',(C,'Sb@() : loc(new (*(Nt@*)0) Lc@) {}'))
v('setpg',('setp(0, 0); setg(0, 0, 0); }','setg(0, 0, 0); setp(0, 0); }'))
v('this',(C,'Sb@() : loc(new (*(Nt@*)0) Lc@) { this->init(); }'))
v('tmp',(C,'Sb@() { Lc@* q = new (*(Nt@*)0) Lc@; loc = q; init(); }'))
v('lcctor',('Lc@() __asm__("fn_00bb2374");','Lc@() throw() __asm__("fn_00bb2374");'))
v('thrownew',(C,'Sb@() throw() : loc(new (*(Nt@*)0) Lc@) { init(); }'))
v('inithrow',('void init() {','void init() throw() {'))
v('initord',('igc = &gc; ipc = &pc; setp','ipc = &pc; igc = &gc; setp'))
v('initord2',('igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc;','igf = &gf; ign = &gn; igc = &gc; ipf = &pf; ipn = &pn; ipc = &pc;'))
v('initord3',('igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc;','ipf = &pf; igf = &gf; ipn = &pn; ign = &gn; ipc = &pc; igc = &gc;'))
v('setp3',('*ipf = a; *ipn = a; *ipc = b;','*ipf = a; *ipc = b; *ipn = a;'))
v('ini0',('ini(f, 0)','ini(f, 0u)'),('int w) {','unsigned w) {'))
v('zeroctor',(C,'Sb@() : gf(0), pf(0), loc(new (*(Nt@*)0) Lc@) { init(); }'))
v('sb',('Fb@(Fi@* f) : Sb@<E>()','Fb@(Fi@* f)'))
v('nt2',('new (*(Nt@*)0) Lc@','new (nt@) Lc@'),('enum Un@','extern const Nt@ nt@; enum Un@'))
v('clear',('{ ini(f, 0); }','{ fi = 0; ini(f, 0); }'))
for a,b,J,sy in (('nar',nb,JN,('00baf4d4','_ZN10W_00bafa54C2Ev')),('wide',wb,JW,('00bb46bc','_ZN10W_00bb41b4C2Ev'))):
  R=run(*sy,J,['-O2']); print(a,[(x[0],J[x[2]][1][0],x[1][:300] if x[0]>9000 else '') for x in R])
