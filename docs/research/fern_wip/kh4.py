from hv1 import *; import itertools
s=open(S+'/hp/kh3a.cpp').read(); init('00c894f0',s); J=[]
k=s.index('static inline bool ok('); e=s.index('// as'); pre=s[:k]
EQ=['static inline bool eq(float x, float y, float t) { return ab(x - y) <= t; }','static inline bool eq(float x, float y, float t) { return !(ab(x - y) > t); }','static inline bool eq(float x, float y, float t) { return t >= ab(x - y); }','static inline bool eq(float x, float y, float t) { return !(t < ab(x - y)); }','static inline bool eq(float x, float y, float t) { if (ab(x - y) > t) return false; return true; }','static inline bool eq(float x, float y, float t) { if (t < ab(x - y)) return false; return true; }']
C=['W c; c.crs(m.a, m.b);','W c; c.crs(m.col(0), m.col(1));']
Q='eq(m.%s.len2(), 1.0f, t)'
BD=['if (!%s || !%s || !%s) return false; CC return c.eq3(m.c, t);','if (!%s) return false; if (!%s) return false; if (!%s) return false; CC return c.eq3(m.c, t);','if (%s && %s && %s) { CC return c.eq3(m.c, t); } return false;','if (%s) if (%s) if (%s) { CC return c.eq3(m.c, t); } return false;','for (int i = 0; i < 3; i++) if (!eq(m.col(i).len2(), 1.0f, t)) return false; CC return c.eq3(m.c, t);',
 'bool r = true; for (int i = 0; i < 3; i++) if (!eq(m.col(i).len2(), 1.0f, t)) { r = false; break; } if (!r) return false; CC return c.eq3(m.c, t);','const W* v = &m.a; for (int i = 0; i < 3; i++, v++) if (!eq(v->len2(), 1.0f, t)) return false; CC return c.eq3(m.c, t);',
 'const W& x = m.a; const W& y = m.b; const W& z = m.c; if (!eq(x.len2(), 1.0f, t) || !eq(y.len2(), 1.0f, t) || !eq(z.len2(), 1.0f, t)) return false; W c; c.crs(x, y); return c.eq3(z, t);']
for (a,q),(b,bd),(c,cc),h in itertools.product(enumerate(EQ),enumerate(BD),enumerate(C),range(2)):
  x=bd.replace('CC',cc); n=x.count('%s'); x=x%tuple(Q%z for z in 'abc'[:n]) if n else x
  if h: q=q.replace('inline bool','inline hkBool')
  J.append((pre+q+'\nhkBool f_(const M3& m, float t) { '+x+' }\n'+s[e:],(a,b,c,h)))
ev(J,out='hp/kh4a',top=6); raw(open(S+'/hp/kh4a.cpp').read(),n=0,m=30)
s=open(S+'/hp/kh2b.cpp').read(); init('00fc5218',s); i=s.index('for (int i = 0'); e=s.index('}\n// as'); J=[]
sw=s[s.index('switch (o->ty())'):e]; sw=sw[:sw.rindex('}')]
sw2='const int ty = o->ty(); if (ty == 2) stub_a(o, s, 0); else if (ty == 7) stub_b(o, s, 0); '
for (g,x) in enumerate([sw,sw2]):
 for n,b in enumerate(['for (int i = 0; i < n; i++) { const int k = m_32[i] - 1; if (k >= 0) { Sh* s = m_20[k]; if (s) { Ov* o = s->m_12; if (o) { SW } } } } ','for (int i = 0; i < n; i++) { const int k = m_32[i] - 1; if (k < 0) continue; Sh* const s = m_20[k]; if (s == 0) continue; Ov* const o = s->m_12; if (o == 0) continue; SW } ','for (int i = 0; i < n; i++) { const long k = m_32[i] - 1; if (k < 0) continue; Sh* s = m_20[k]; if (!s) continue; Ov* o = s->m_12; if (!o) continue; SW } ','for (int i = 0; i < n; i++) { const int k = m_32[i] - 1; if (k < 0) continue; Sh** sp_ = &m_20[k]; Sh* s = *sp_; if (!s) continue; Ov* o = s->m_12; if (!o) continue; SW } ','int i = 0; do { const int k = m_32[i] - 1; if (k >= 0) { Sh* s = m_20[k]; if (s) { Ov* o = s->m_12; if (o) { SW } } } } while (++i != n); ','for (int i = 0; i < n; i++) { Sh* s = 0; const int k = m_32[i] - 1; if (k >= 0) s = m_20[k]; if (!s) continue; Ov* o = s->m_12; if (!o) continue; SW } ','int k; for (int i = 0; i < n; i++) { k = m_32[i] - 1; if (k < 0) continue; Sh* s = m_20[k]; if (!s) continue; Ov* o = s->m_12; if (!o) continue; SW } ','for (int i = 0; i < n; i++) { const int* p = &m_32[i]; const int k = *p - 1; if (k < 0) continue; Sh* s = m_20[k]; if (!s) continue; Ov* o = s->m_12; if (!o) continue; SW } ','for (int i = 0; i < n; i++) { Ov* o; Sh* s; int k; if ((k = m_32[i] - 1) < 0 || (s = m_20[k]) == 0 || (o = s->m_12) == 0) continue; SW } ']): J.append((s[:i]+b.replace('SW',x)+s[e:],(g,n)))
ev(J,out='hp/kh4b',top=6); raw(open(S+'/hp/kh4b.cpp').read(),n=0,m=20)
