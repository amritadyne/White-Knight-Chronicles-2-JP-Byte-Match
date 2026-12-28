from hv1 import *; import itertools
s=open(S+'/hp/ju4b.cpp').read(); init('00d8b37c',s)
i=s.index('static inline void tr2('); e=s.index('\n',i); T0=s[i:e]; print(T0)
D=['const hkV &a = t.col(0), &b = t.col(1), &c = t.col(2), &d = t.col(3);','const hkV &d = t.col(3), &a = t.col(0), &b = t.col(1), &c = t.col(2);','const hkV* const r = &t.a; const hkV &a = r[0], &b = r[1], &c = r[2], &d = r[3];','const hkV &a = t.a, &b = t.b, &c = t.c, &d = t.d;']
M=['V4 x = vec_madd(vec_splat(q.q, 0), a.q, d.q); x = vec_madd(vec_splat(q.q, 1), b.q, x); x = vec_madd(vec_splat(q.q, 2), c.q, x); o[i].q = x;','V4 x = d.q; x = vec_madd(vec_splat(q.q, 0), a.q, x); x = vec_madd(vec_splat(q.q, 1), b.q, x); x = vec_madd(vec_splat(q.q, 2), c.q, x); o[i].q = x;']
L=['for (int i = 1; i >= 0; i--) {','for (int i = n - 1; i >= 0; i--) {','for (int i = n; --i >= 0; ) {']
P=['const Tr t(t0);','Tr t; { hkV* const d_ = &t.a; const hkV* const s_ = &t0.a; for (int i = 0; i < 4; i++) d_[i] = s_[i]; }','Tr t; for (int i = 0; i < 4; i++) (&t.a)[i] = t0.col(i);']
J=[]
for (x,p),(a,d),(b,m),(c,l) in itertools.product(enumerate(P),enumerate(D),enumerate(M),enumerate(L)):
  J.append((s.replace(T0,'static inline void tr2(hkV* o, const Tr& t0, const hkV* p, int n) { '+p+' '+d+' '+l+' const hkV& q = p[i]; '+m+' } }'),(x,a,b,c)))
ev(J,out='hp/ju6',top=8); raw(open(S+'/hp/ju6.cpp').read(),n=0,m=70)
