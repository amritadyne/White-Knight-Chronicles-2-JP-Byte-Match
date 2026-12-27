from rf1 import *
import tryd,itertools
s0=open(S+'/u2/rk24.py').read(); exec(s0[s0.index("h='''"):s0.index("# beg/cur")])
AS={'m':'r.ass(s);','i':'if (&r != &s) { if (r.p) { fn_00b2f4a0(r.p); r.p = 0; } Sb* q = s.p; r.p = q; if (q) q->ad(); }','j':'if (&r != &s) { r.rel(); Sb* q = s.p; r.p = q; if (q) q->ad(); }','k':'if (&r != &s) { r.rel(); r.st(s.p); }'}
AC={'m':'r.ass(s);','i':'if (&r != &s) { Sb* q = s.p; r.p = q; if (q) q->ad(); }','k':'if (&r != &s) { r.st(s.p); }'}
h=h.replace('void ass(','void rel() { if (p) { fn_00b2f4a0(p); p = 0; } } void st(Sb* q) { p = q; if (q) q->ad(); } void ass(')
SE=[('void set(u32 b, u32 e) { beg = b; end = e; cur = b; }','g.set(off, e); m_12 = g.beg;'),('void set(u32 b, u32 e) { beg = b; end = e; cur = b; }','g.set(off, e); m_12 = g.gb();'),('void set(u32 b, u32 e) { cur = b; beg = b; end = e; }','g.set(off, e); m_12 = g.beg;'),('void set(u32 b, u32 e) { beg = b; cur = b; end = e; }','g.set(off, e); m_12 = g.beg;'),('u32 set(u32 b, u32 e) { beg = b; end = e; cur = b; return beg; }','m_12 = g.set(off, e);'),('u32 set(u32 b, u32 e) { beg = b; u32 t = beg; end = e; cur = b; return t; }','m_12 = g.set(off, e);'),('void set(u32 b, u32 e) { beg = b; end = e; }','g.set(off, e); m_12 = g.beg; g.cur = off;'),('void set(u32 b, u32 e) { beg = b; end = e; }','g.set(off, e); g.cur = off; m_12 = g.beg;')]
def run(addr,df,sym,A):
 V=[];N=[]
 for vv in (('u32','volatile u32','u32'),('u32','u32','u32')):
  for k,a in A.items():
   for sd,su in SE:
    for z in ('u32 z = s.sz(); if (z > off) {','u32 z; if (off < (z = s.sz())) {','u32 z = s.p->m_12; if (z > off) {'):
     b=z+' if (!n) n = z - off; u32 e = n + off; if (z < e) { '+TW+' return; } '+a+' '+su+' }'
     V.append(h+'struct Rg { %s cur; %s beg; %s end; '%vv+sd+' u32 gb() const { return beg; } };\n'+'struct Bs { Rg g; u32 m_12; Rf r; void st(const volatile Rf& s, u32 off, u32 n); Bs(const volatile Rf& s, u32 off, u32 n); };\n'+df+' { '+b+' }\n// as '+sym+' '+addr+'\n'); N.append((vv,k,sd,su,z))
 r=tryd.score(addr,V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:1500]); open(S+'/keep/qz_%s.cpp'%addr,'w').write(V[i])
run('00b2f5a8','void Bs::st(const volatile Rf& s, u32 off, u32 n)','._ZN2Bs2stERVK2Rfjj',AS)
run('00b2f978','Bs::Bs(const volatile Rf& s, u32 off, u32 n)','._ZN2BsC1ERVK2Rfjj',AC)
