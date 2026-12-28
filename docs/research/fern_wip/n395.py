import sys,random; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n381; from n381 import *
nb=open(S+'/w24b.cpp').read(); wb=open(S+'/w27.cpp').read(); JN=[];JW=[]
def v(n,*ab):
  for b,x,J in ((nb,'_00bafa54',JN),(wb,'_00bb41b4',JW)):
    t=b
    for u,w in ab:
      u=u.replace('@',x); w=w.replace('@',x)
      if u not in t: print('no',n,u); return
      t=t.replace(u,w)
    J.append((t,(n,)))
SBC='Sb@() : loc(new (*(Nt@*)0) Lc@) { init(); }'; FBC='explicit Fb@(Fi@* f) : Sb@<E>() { ini(f, 0); }'
I='void init() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc; setp(0, 0); setg(0, 0, 0); }'
v('virt',(I,'void init();'),('template <class E> struct Fb@','template <class E> inline void Sb@<E>::init() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc; setp(0, 0); setg(0, 0, 0); }\ntemplate <class E> struct Fb@'))
v('out',(SBC,'Sb@();'),('template <class E> struct Fb@','template <class E> inline Sb@<E>::Sb@() : loc(new (*(Nt@*)0) Lc@) { init(); }\ntemplate <class E> struct Fb@'))
v('ocT',('void setp(E* a, E* b) { *ipf','void setp(E* a, E* b) { setp(a, a, b); } void setp(E* a, E* n, E* b) { *ipf'),('*ipn = a; *ipc','*ipn = n; *ipc'))
v('pu',('*ipn = a;','*ipn = *ipf;'))
v('q',('new (&fin@) Fb','::new (&fin@) Fb'))
v('ptr',('static Mb@ sti;','static Mb@ sti; Sb@<E>* s = this; '),)
v('p2',('Sb@<E>::init(); sa','init(); sa')) if 0 else None
v('locp',('Lc@* loc;','Lc@* loc; void sl(Lc@* p) { loc = p; }'),(SBC,'Sb@() { sl(new (*(Nt@*)0) Lc@); init(); }'))
v('emptyloopctor',(SBC,'Sb@() : loc(new (*(Nt@*)0) Lc@) { init(); for (int i = 0; i < 2; ++i) ; }'))
v('exb',('Fb@(Un@ u) : Sb@<E>(u) {}','Fb@(Un@ u) : Sb@<E>(u) {} explicit Fb@(int) : Sb@<E>() {}'))
v('mxl',('Mx@ mx; E *gf','Mx@ mx; Lk@* q() { return 0; } E *gf'))
# move EH: destructor of locale holder, try in ctor
v('lcctorinl',('Lc@() __asm__("fn_00bb2374");','Lc@() { in(); } void in() __asm__("fn_00bb2374");'))
v('lcdtorsimple',('~Sb@() { delete loc; }','~Sb@() { delete loc; loc = 0; }'))
v('sbdtorext',('virtual ~Sb@() { delete loc; }','virtual ~Sb@();'))
v('inch',('In@(Sb@<E>* s, bool x) : ch(0) { init(s, x); }','In@(Sb@<E>* s, bool x) { init(s, x); ch = 0; }'))
v('inch2',('In@(Sb@<E>* s, bool x) : ch(0)','In@(Sb@<E>* s, bool x = false) : ch(0)'))
v('expl',('Os@(Sb@<E>* s, bool x) {','explicit Os@(Sb@<E>* s, bool x = false) {'))
v('ibctor',('Ib@() {}','Ib@() : sd(0) {}'))
for a,b,J,sy in (('nar',nb,JN,('00baf4d4','_ZN10W_00bafa54C2Ev')),('wide',wb,JW,('00bb46bc','_ZN10W_00bb41b4C2Ev'))):
  R=run(*sy,J,['-O2']); print(a,[(x[0],J[x[2]][1][0],x[1][:300] if x[0]>9000 else '') for x in R])
