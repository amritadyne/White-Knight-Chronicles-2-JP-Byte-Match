from hv1 import *; from pm import PM as A; import itertools
s=open(S+'/hp/v_00c894f0.cpp').read(); J=[]
i=s.index('hkBool f_(')+len('hkBool f_(const M3& m, float t) { '); e=s.index('}\n// as')
init('00c894f0',s)
def X(f): return [f%c for c in 'abc']
xs=['ab(m.%s.len2() - 1.0f)','ab(1.0f - m.%s.len2())','ab(m.%s.dot3(m.%s) - 1.0f)']
E='W c; c.crs(m.a, m.b); return c.eq3(m.c, t); '; E2='W c; c.crs(m.a, m.b); return m.c.eq3(c, t); '
A_=[ab.replace('%s','{}') for ab in xs[:1]]
for x in A_:
  a,b,c=[x.format(k) for k in 'abc']
  B=['if (%s > t || %s > t || %s > t) return false; '%(a,b,c),'if (t < %s || t < %s || t < %s) return false; '%(a,b,c),'if (!(%s <= t && %s <= t && %s <= t)) return false; '%(a,b,c),'if (!(t >= %s && t >= %s && t >= %s)) return false; '%(a,b,c),
     'if (!ok(m.a, t)) return false; if (!ok(m.b, t)) return false; if (!ok(m.c, t)) return false; ','if (!ok(m.a, t) || !ok(m.b, t) || !ok(m.c, t)) return false; ']
  for (q,z),(r,y) in itertools.product(enumerate(B),enumerate([E,E2])):
    for k,o in enumerate(['static inline bool ok(const W& a, float t) { return ab(a.len2() - 1.0f) <= t; }\n','static inline hkBool ok(const W& a, float t) { return ab(a.len2() - 1.0f) <= t; }\n','static inline bool ok(const W& a, float t) { return ab(a.len2() - 1.0f) < t; }\n','static inline bool ok(const W& a, float t) { return !(t < ab(a.len2() - 1.0f)); }\n','static inline bool ok(const W& a, float t) { const float l = a.len2(); return ab(l - 1.0f) <= t; }\n','static inline int ok(const W& a, float t) { return ab(a.len2() - 1.0f) <= t; }\n']):
      if q<4 and k: continue
      J.append((s[:i-len('hkBool f_(const M3& m, float t) { ')]+o+s[i-len('hkBool f_(const M3& m, float t) { '):i]+z+y+s[e:],(q,r,k)))
      J.append((s[:i-len('hkBool f_(const M3& m, float t) { ')]+o+s[i-len('hkBool f_(const M3& m, float t) { '):i]+z+y.replace('return ','if (!').replace('t); ','t)) return false; return true; ')+s[e:],(q,r,k,'r')))
ev(J,out='hp/kh3a',top=4); raw(open(S+'/hp/kh3a.cpp').read(),n=0,m=30)
s=open(S+'/hp/kh2b.cpp').read(); init('00fc5218',s); o='const int k = m_32[i] - 1; if (k < 0) continue; Sh* s = m_20[k];'; J=[]
for k,x in enumerate(['int k = m_32[i]; k--; if (k < 0) continue; Sh* s = m_20[k];','int k = m_32[i]; k = k - 1; if (k < 0) continue; Sh* s = m_20[k];','const int& kr = m_32[i]; const int k = kr - 1; if (k < 0) continue; Sh* s = m_20[k];','const int j = m_32[i]; const int k = j - 1; if (k < 0) continue; Sh* s = m_20[k];','if (m_32[i] - 1 < 0) continue; Sh* s = m_20[m_32[i] - 1];','const int k = m_32[i] - 1; Sh* s = k >= 0 ? m_20[k] : 0;','int k = m_32[i]; if (--k < 0) continue; Sh* s = m_20[k];','Sh* s = g_(m_32[i]);','const int k = c_(i); if (k < 0) continue; Sh* s = m_20[k];']):
  t=s.replace(o,x).replace('Ls* m_44; void f();','Ls* m_44; void f(); Sh* g_(int j) { const int k = j - 1; return k < 0 ? 0 : m_20[k]; } int c_(int i) const { return m_32[i] - 1; }')
  for v in range(4):
    u=t.replace('int* m_32;','Ax<int> m_32;').replace('struct Ov;','template <class T> struct Ax { T* d; T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } }; struct Ov;',1) if v&1 else t
    if v&2: u=u.replace('Sh** m_20;','Ax<Sh*> m_20;') if v&1 else u.replace('for (int i = 0; i < n; i++) {','for (int i = 0; i < n; ++i) { int* const q = m_32;').replace('m_32[i]','q[i]')
    J.append((u,(k,v)))
ev(J,out='hp/kh3b',top=4); raw(open(S+'/hp/kh3b.cpp').read(),n=0,m=20)
