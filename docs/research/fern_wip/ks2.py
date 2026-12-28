from hv1 import *; from pm import PM as A; import itertools
A+='''struct Tf4 { W c0, c1, c2, c3; inline W& col(int i) { return (&c0)[i]; } inline const W& col(int i) const { return (&c0)[i]; } CPY };
'''
s=A+'''TPD
struct Sh { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void s8(); virtual void s9(); virtual void s10(); virtual void s11(); virtual void s12(); virtual void s13(); virtual void s14(); virtual void s15(); virtual void gv(const void* i, int n, W* v) const; };
struct Ct : RO { u32 z[4]; Sh* m_24; u32 y; Tf4 m_32; void gv(const void* i, int n, W* v) const; };
void Ct::gv(const void* i, int n, W* v) const { m_24->gv(i, n, v); BODY }
// as ._ZNK2Ct2gvEPKviP1W 00d8bec8
'''
init('00d8bec8',s.replace('BODY','').replace('TPD','').replace('CPY','')); J=[]
Y=['const V4 b = v.q; ','']
TP=[]
for b in ('v.q','b'):
  for o in ('o.q = vec_sel(r, b, MK);','o.q = vec_sel(r, v.q, MK);'):
    TP.append('static inline void tp(W& o, const Tf4& t, const W& v) { '+('const V4 b = v.q; ' if b=='b' or 'r, b' in o else '')+'V4 r = vec_madd(vec_splat(%s, 0), t.c0.q, t.col(3).q); r = vec_madd(vec_splat(%s, 1), t.col(1).q, r); r = vec_madd(vec_splat(%s, 2), t.col(2).q, r); '%(b,b,b)+o+' }')
MK=['kw','kwx','kws','g_01217390']
MD='static const U4 kwx = {0,0,0,0xffffffff}; extern const U4 g_01217390; '
C=['','Tf4() {} Tf4(const Tf4& o) { c0 = o.c0; col(1) = o.col(1); col(2) = o.col(2); col(3) = o.col(3); }','Tf4() {} Tf4(const Tf4& o) { const V4 a = o.c0.q; const V4 b = o.col(1).q; const V4 d = o.col(2).q; const V4 e = o.col(3).q; c0.q = a; col(1).q = b; col(2).q = d; col(3).q = e; }','Tf4() {} Tf4(const Tf4& o) : c0(o.c0), c1(o.c1), c2(o.c2), c3(o.c3) {}']
T=['const Tf4 t = m_32; ','const Tf4& t = m_32; ','Tf4 t; t = m_32; ']
L=['for (int k = n - 1; k >= 0; k--) { tp(v[k], t, v[k]); } ','for (int k = n - 1; k >= 0; --k) { W& x = v[k]; tp(x, t, x); } ','W* p = v + n; for (int k = n - 2; k >= -1; k--) { p--; tp(*p, t, *p); } ','W* p = v + n - 1; for (int k = n - 2; k >= -1; k--) { tp(*p, t, *p); p--; } ','W* p = &v[n - 1]; for (int k = n - 1; k >= 0; k--, p--) { tp(*p, t, *p); } ','W* p = &v[n - 1]; n--; do { tp(*p, t, *p); p--; n--; } while (n >= 0); ','int k = n - 1; do { tp(v[k], t, v[k]); } while (--k >= 0); ','int k = n - 1; do { tp(v[k], t, v[k]); k--; } while (k >= 0); ']
for (a,tp),(b,m),(c,cc),(d,t),(e,l) in itertools.product(enumerate(TP),enumerate(MK[:2]+MK[3:]),enumerate(C),enumerate(T),enumerate(L)):
  J.append((s.replace('TPD',MD+tp.replace('MK',m)).replace('CPY',cc).replace('BODY',t+l),(a,b,c,d,e)))
print(len(J)); ev(J,out='hp/ks2',top=5); raw(open(S+'/hp/ks2.cpp').read(),n=0,m=45)
