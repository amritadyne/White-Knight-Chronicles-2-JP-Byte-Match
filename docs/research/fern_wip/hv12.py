from hv10 import *
b=open(S+'/hp/v_00de6108.cpp').read(); import re
init('00de6108',b)
ad=re.search(r'Ar\(\) (\{[^}]*\}|: d[^{]*\{\})',b).group(0)
M=[('0',[]),('ss1',[('{ m_24 = 0.05f; m_68.ss(n); m_16 = p[0]->m_16;','{ m_24 = 0.05f; const int k = n; m_68.ss(k); m_16 = p[0]->m_16;')]),
('ci',[('m_16 = p[0]->m_16;','{ const Cv& c = *p[0]; m_16 = c.m_16; }')]),
('in',[('CL(const Cv* const* p, int n);','void in(const Cv* const* p, int n) { m_68.ss(n); m_16 = p[0]->m_16; for (int i = 0; i < n; i++) { m_68[i] = p[i]; p[i]->addr(); } } CL(const Cv* const* p, int n);'),('m_68.ss(n); m_16 = p[0]->m_16; for (int i = 0; i < n; i++) { m_68[i] = p[i]; p[i]->addr(); } m_64','in(p, n); m_64')]),
('in2',[('CL(const Cv* const* p, int n);','void in(const Cv* const* p, int n) { m_68.ss(n); m_16 = p[0]->m_16; for (int i = 0; i < n; i++) { m_68[i] = p[i]; p[i]->addr(); } m_64 = true; up(); } void up(); CL(const Cv* const* p, int n);'),('m_68.ss(n); m_16 = p[0]->m_16; for (int i = 0; i < n; i++) { m_68[i] = p[i]; p[i]->addr(); } m_64 = true;','in(p, n); }\ninline void CL::up() {')])]
VT=[('0',[]),('c1',[('struct CL : Cv, Ct { float m_24;','struct CB : Cv { Ct m_20; CB(int t, float r) : Cv(t, r) {} }; struct CL : Cv, Ct { float m_24;')]),
('base',[('struct CL : Cv, Ct { float m_24;','struct CB : Cv, Ct { CB(int t, float r) : Cv(t, r) {} }; struct CL : CB { float m_24;'),(': Cv(22, 0.0f)',': CB(22, 0.0f)')]),
('noctinl',[('struct Ct { Ct() {} virtual ~Ct() {}','struct Ct { virtual ~Ct() {}')])]
V=[]
for n,m in M:
  for v,t in VT:
    for a,ar in perms(): V.append((n+v+a,(ad,ar[1]),*m,*t))
if __name__=='__main__': go('00de6108',b,V,m=30,sh=0)
