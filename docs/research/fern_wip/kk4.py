from hv1 import *; from pm import PM as A; import itertools
s=A+'''static inline float ab(float x) { return __builtin_fabsf(x); }
static inline hkBool nz(const W& w, float t) { return ab(w.len2() - 1.0f) > t; }
static inline bool nz2(const W& w, float t) { const float d = ab(w.len2() - 1.0f); return t < d; }
hkBool f_(const M3& m, float t) { X_ W c; c.crs(m.a, m.b); return c.eq3(m.c, t); }
// as ._Z2f_RK2M3f 00c894f0
'''
init('00c894f0',s); J=[]
D=['float d; ','float d = 0; ','float e = t, d; ','float d, e = t; ']
S1=['d = ab(m.%s.len2() - 1.0f); ','d = m.%s.len2(); d = ab(d - 1.0f); ','d = m.%s.len2() - 1.0f; d = ab(d); ','d = m.%s.len2() - 1.0f; if (d < 0) d = -d; ']
C=['if (d > T) return false; ','if (T < d) return false; ','if (!(d <= T)) return false; ']
for (a,d),(b,x),(c,y) in itertools.product(enumerate(D),enumerate(S1),enumerate(C)):
  y=y.replace('T','e' if 'e =' in d else 't')
  J.append((s.replace('X_',d+''.join(x%k+y for k in 'abc')),(a,b,c)))
  J.append((s.replace('X_',d+x%'a'+'bool r = %s; '%y[4:y.index(') r')]+''.join('if (!r) { %s r = %s; } '%(x%k,y[4:y.index(') r')]) for k in 'bc')+'if (r) return false;'),(a,b,c,'r')))
for f in ('nz','nz2'):
  J.append((s.replace('X_','if (%s(m.a, t) || %s(m.b, t) || %s(m.c, t)) return false;'%(f,f,f)),f)); J.append((s.replace('X_','if (%s(m.a, t)) return false; if (%s(m.b, t)) return false; if (%s(m.c, t)) return false;'%(f,f,f)),f+'s'))
  J.append((s.replace('X_','if (%s(m.a, t) | %s(m.b, t) | %s(m.c, t)) return false;'%(f,f,f)),f+'o'))
  J.append((s.replace('X_ W c; c.crs(m.a, m.b); return c.eq3(m.c, t);','if (!%s(m.a, t) && !%s(m.b, t) && !%s(m.c, t)) { W c; c.crs(m.a, m.b); return c.eq3(m.c, t); } return false;'%(f,f,f)),f+'n'))
ev(J,out='hp/kk4',top=8)
