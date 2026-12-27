from rf1 import *
import tryd,itertools
s0=open(S+'/u2/rk26.py').read(); exec(s0[s0.index("s0=open"):s0.index("R={")])
RL='Sb* t = r.p; if (t) { fn_00b2f4a0(t); r.p = 0; } '
AS['p']='{ const volatile Rf* o = &s; Rf* d = &r; if (d != o) { if (d->p) { fn_00b2f4a0(d->p); d->p = 0; } Sb* q = o->p; d->p = q; if (q) q->ad(); } }'
AS['q']='{ Rf* d = &r; if (d != &s) { if (d->p) { fn_00b2f4a0(d->p); d->p = 0; } Sb* q = s.p; d->p = q; if (q) q->ad(); } }'
AS['r']='{ Rf& d = r; if (&d != &s) { d.rel(); d.p = s.p; if (d.p) d.p->ad(); } }'
AS['s']='if (&r != &s) { r.rel(); r.p = s.p; if (r.p) r.p->ad(); }'
AS['t']='if (&s != &r) { r.rel(); r.as2(s); }'
AS['u']='if (!r.sm(s)) { r.rel(); r.as2(s); }'
AS['v']='r.ass2(s);'
AS['w']='r.ass3(&s);'
h=h.replace('void rel()','bool sm(const volatile Rf& o) const { return this == &o; } void as2(const volatile Rf& o) { p = o.p; if (p) p->ad(); } void ass2(const volatile Rf& o) { if (this != &o) { rel(); p = o.p; if (p) p->ad(); } } void ass3(const volatile Rf* o) { if (this != o) { rel(); p = o->p; if (p) p->ad(); } } void rel()')
R=[('void set(u32 b, u32 e) { beg = b; end = e; cur = b; }','g.set(off, e); m_12 = g.beg;'),('void set(u32 b, u32 e) { beg = b; cur = b; end = e; }','g.set(off, e); m_12 = g.beg;'),('void set(u32 b, u32 e) { cur = b; beg = b; end = e; }','g.set(off, e); m_12 = g.beg;'),('void set(u32 b, u32 e) { beg = b; end = e; }  void sc(u32 c) { cur = c; }','g.set(off, e); m_12 = g.beg; g.sc(off);'),('void set(u32 b, u32 e) { beg = b; end = e; } void sc(u32 c) { cur = c; }','Rg* k = &g; k->set(off, e); m_12 = g.beg; k->sc(off);')]
VS=[];NS=[]
for k,a in AS.items():
  for i,(sd,su) in enumerate(R):
     b='u32 z = s.sz(); if (z > off) { if (!n) n = z - off; u32 e = n + off; if (z < e) { '+TW+' return; } '+a+' '+su+' }'
     cl='struct Rg { u32 cur; volatile u32 beg; u32 end; '+sd+' };\nstruct Bs { Rg g; u32 m_12; Rf r; void st(REF, u32 off, u32 n); Bs(REF, u32 off, u32 n); };\n'.replace('REF','const volatile Rf& s')
     VS.append((h+cl,b)); NS.append((k,i))
def go2(addr,mk,sym):
 V=[mk(*x)+'\n// as '+sym+' '+addr+'\n' for x in VS]
 r=tryd.score(addr,V,['-O3']); print([(n[0]+str(n[1]),x[0]) for n,x in zip(NS,r) if x[0]<60]); i=min(range(len(V)),key=lambda i:r[i][0]); print(NS[i],'; '.join(r[i][1])[:1000]); open(S+'/keep/qz_%s.cpp'%addr,'w').write(V[i])
RR='const volatile Rf& s'
go2('00b2f5a8',lambda c,b:c+'void Bs::st(%s, u32 off, u32 n) { %s }'%(RR,b),'._ZN2Bs2stERVK2Rfjj')
go2('00b2f978',lambda c,b:c+'inline void Bs::st(%s, u32 off, u32 n) { %s }\nBs::Bs(%s, u32 off, u32 n) { st(s, off, n); }'%(RR,b,RR),'._ZN2BsC1ERVK2Rfjj')
