from hv1 import *; from pm import PM as A; import itertools
s=A+'''static inline float ab(float x) { return __builtin_fabsf(x); }
static inline float mx(float a, float b) { return a > b ? a : b; }
hkBool f_(const M3& m, float t) { X_ W c; c.crs(m.a, m.b); return c.eq3(m.c, t); }
// as ._Z2f_RK2M3f 00c894f0
'''
init('00c894f0',s); J=[]
AB=['__builtin_fabsf(L - 1.0f)','ab(L - 1.0f)','(float)__builtin_fabs(L - 1.0f)','__builtin_fabs(L - 1.0f)']
Ln=['m.%s.len2()','fst(hsum(vec_madd(m.%s.q, m.%s.q, ZERO())))']
T=['if (%s > t) return false; ','if (t < %s) return false; ','{ const float d = %s; if (d > t) return false; } ','{ const float d = %s; if (t < d) return false; } ','{ const float d = %s; const float e = t; if (e < d) return false; } ','{ const float d = %s; if (!(d <= t)) return false; } ']
for (a,x),(b,l),p in itertools.product(enumerate(AB),enumerate(Ln),itertools.product(range(len(T)),repeat=3)):
  if p[1]!=p[2]: continue
  J.append((s.replace('X_',''.join(T[k]%x.replace('L',l.replace('%s',c)) for k,c in zip(p,'abc'))),(a,b,p)))
for l in range(4):
  for w in ('for (int i = 0; i < 3; i++) { const float d = %s; if (%s) return false; }','int i = 0; do { const float d = %s; if (%s) return false; } while (++i < 3);','float d = 0; for (int i = 0; i < 3; i++) { d = %s; if (%s) return false; }'):
    for c in ('d > t','t < d','!(d <= t)','!(t >= d)'): J.append((s.replace('X_',w%(AB[l].replace('L','m.col(i).len2()'),c)),('loop',l,w[:12],c)))
ev(J,out='hp/kk3',top=8); raw(open(S+'/hp/kk3.cpp').read(),n=0,m=30)
