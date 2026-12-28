from jb1 import *
s=open(S+'/hp/jb1.cpp').read(); init('00e7281c',s)
a='Hv r; r.set(w, 0.0f, 0.0f, 0.0f); const int ix = v2(r);'; assert a in s
s=s.replace('void st(int a, int b, int c) { m_s->st(a, b, c); }','void st(int a, int b, int c) { m_s->st(a, b, c); } int gn() const { return m_s->m_16.n; } int gn2() { return m_s->m_16.size(); } void pv(Hv q) { m_s->m_16.pb(q); } void pw(const Hv& q) { m_s->m_16.pb(q); } int v5(Hv q) { Sc* const s = m_s; const int i = s->m_16.n; s->m_16.pb(q); return i; } int v6(Hv q) { Ar<Hv>& a = m_s->m_16; const int i = a.n; a.pb(q); return i; } int v7(Hv q) { m_s->m_16.pb(q); return m_s->m_16.n - 1; } int v8(Hv q) { const int i = gv(m_s); m_s->m_16.pb(q); return i; } static int gv(const Sc* s) { return s->m_16.n; }',1)
A=[]
vs=['Hv r; r.set(w, 0.0f, 0.0f, 0.0f);','Hv r(w, 0.0f, 0.0f, 0.0f);','Hv r(w, 0.0f, 0.0f);','Hv r; r.x = w; r.w = 0.0f; r.y = 0.0f; r.z = 0.0f;']
for v in vs:
  for i in ('const int ix = gn();','const int ix = gn2();','const int ix = m_s->m_16.n;','Sc* const s = m_s; const int ix = s->m_16.n;'):
    for p in ('pv(r);','pw(r);','m_s->m_16.pb(r);','{ const Hv q = r; m_s->m_16.pb(q); }'): A+=[i+' '+v+' '+p, v+' '+i+' '+p]
  for k in (5,6,7,8): A.append(v+' const int ix = v%d(r);'%k)
  A.append(v+' const int ix = v2(Hv(r));')
J=[(s.replace(a,x),x) for x in A]
ev(J,out='hp/jb2',top=5); raw(open(S+'/hp/jb2.cpp').read(),n=0,m=40)
