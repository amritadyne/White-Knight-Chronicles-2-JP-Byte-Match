from hv1 import *; from pm import PM as A; import itertools
P0='static inline float ab(float x) { return __builtin_fabsf(x); }\n'
s=A+P0+'''EQ
hkBool f_(const M3& m, float t) { X_ W c; c.crs(m.a, m.b); return c.eq3(m.c, t); }
// as ._Z2f_RK2M3f 00c894f0
'''
init('00c894f0',s); J=[]
Eq=['static inline %s eq_(float x, float y, float t) { const float d = ab(x - y); return %s; }','static inline %s eq_(float x, float y, float t) { const float d = ab(x - y); if (%s) return true; return false; }','static inline %s eq_(const float& x, const float& y, const float& t) { const float d = ab(x - y); return %s; }','static inline %s eq_(float x, float y, float t_) { const float d = ab(x - y), t = t_; return %s; }','static inline %s eq_(float x, float y, float t) { float d = x - y; if (d < 0) d = -d; return %s; }']
C=['d <= t','t >= d','!(d > t)','!(t < d)','d < t','t > d']
U=['if (!E(a)) return false; if (!E(b)) return false; if (!E(c)) return false;','if (!E(a) || !E(b) || !E(c)) return false;','if (!(E(a) && E(b) && E(c))) return false;','hkBool r = E(a); if (r) r = E(b); if (r) r = E(c); if (!r) return false;','const float e = t; if (!E(a)) return false; { const float t = e; if (!E(b)) return false; if (!E(c)) return false; }','hkBool r0 = E(a); if (!r0) return false; hkBool r1 = E(b); if (!r1) return false; hkBool r2 = E(c); if (!r2) return false;']
for (a,q),(b,c),(d,u),(g,ty) in itertools.product(enumerate(Eq),enumerate(C),enumerate(U),enumerate(['bool','hkBool'])):
  J.append((s.replace('EQ',q%(ty,c)).replace('X_',re.sub(r'E\((\w)\)',r'eq_(m.\1.len2(), 1.0f, t)',u)),(a,b,d,g)))
ev(J,out='hp/kk2',top=6); raw(open(S+'/hp/kk2.cpp').read(),n=0,m=30)
