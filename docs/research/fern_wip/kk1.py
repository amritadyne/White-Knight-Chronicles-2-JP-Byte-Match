from hv1 import *; from pm import PM as A; import itertools
P0='static inline float ab(float x) { return __builtin_fabsf(x); }\n'
s=A+P0+'''hkBool f_(const M3& m, float t) { X W c; c.crs(m.a, m.b); return c.eq3(m.c, t); }
// as ._Z2f_RK2M3f 00c894f0
'''
init('00c894f0',s); J=[]
F=['if (ab(m.%s.len2() - 1.0f) > t) return false; ','if (t < ab(m.%s.len2() - 1.0f)) return false; ','if (!eq_(m.%s.len2(), 1.0f, t)) return false; ']
for h,q in itertools.product(range(3),range(4)):
  e=['return ab(x - y) <= t;','return !(ab(x - y) > t);','return t >= ab(x - y);','return !(t < ab(x - y));'][q]
  for cr in ('c.crs(m.a, m.b);','c.crs(m.col(0), m.col(1));'):
    x=''.join(F[h]%c for c in 'abc'); J.append((s.replace('X W','static_ W').replace('static_ W',x+'W').replace('hkBool f_','static inline bool eq_(float x, float y, float t) { %s }\nhkBool f_'%e).replace('c.crs(m.a, m.b);',cr),(h,q,cr)))
ev(J,out='hp/kk1a',top=4); raw(open(S+'/hp/kk1a.cpp').read(),n=0,m=30)
