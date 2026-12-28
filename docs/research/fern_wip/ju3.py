from hv1 import *; import itertools
s=open(S+'/hp/ju2a.cpp').read(); init('00d8b37c',s)
i=s.index('void Cp::ab('); e=s.index('// as'); print(s[i:e])
LL=['for (int i = 1; i >= 0; i--) tp(z[i], l, (&m_32)[i]);','for (int i = 0; i < 2; i++) tp(z[i], l, (&m_32)[i]);','tr2(z, l, &m_32, 2);','tr3(z, l, &m_32, 2);','tr4(z, l, &m_32, 2);','tr5(z, l, &m_32, 2);','int i = 1; do { tp(z[i], l, (&m_32)[i]); i--; } while (i >= 0);']
CC=['Tr l; for (int i = 0; i < 4; i++) (&l.a)[i] = (&t.a)[i];','Tr l; { hkV* const d = &l.a; const hkV* const s = &t.a; for (int i = 0; i < 4; i++) d[i] = s[i]; }','Tr l; { hkV* d = &l.a; const hkV* s = &t.a; for (int i = 4; i > 0; i--) *d++ = *s++; }','Tr l; { V4* const d = (V4*)&l; const V4* const s = (const V4*)&t; for (int i = 0; i < 4; i++) d[i] = s[i]; }','Tr l; l.a = t.a; l.b = t.b; l.c = t.c; l.d = t.d;','Tr l(t);','Tr l; l = t;','Tr l; (&l.a)[0] = t.col(0); (&l.a)[1] = t.col(1); (&l.a)[2] = t.col(2); (&l.a)[3] = t.col(3);','const Tr& l = t;']
K=[][:0]+['const V4 k = sp(m_16 + r);','V4 k; { union { float f[4]; V4 q; } u; u.f[0] = m_16 + r; k = vec_splat(u.q, 0); }','hkV k; k.q = sp(m_16 + r);']
E=['o[0].q = vec_sub(vec_min(z[0].q, z[1].q), KK); o[1].q = vec_add(vec_max(vec_sld(z[0].q, z[0].q, 0), z[1].q), KK);','hkV a, b; a = b = z[0]; a.q = vec_min(a.q, z[1].q); b.q = vec_max(b.q, z[1].q); o[0].q = vec_sub(a.q, KK); o[1].q = vec_add(b.q, KK);','V4 a = z[0].q, b = vec_sld(a, a, 0); for (int i = 1; i < 2; i++) { a = vec_min(a, z[i].q); b = vec_max(b, z[i].q); } o[0].q = vec_sub(a, KK); o[1].q = vec_add(b, KK);']
H2='''static inline void tr2(hkV* o, const Tr t, const hkV* p, int n) { for (int i = 0; i < n; i++) tp(o[i], t, p[i]); }
static inline void tr3(hkV* o, const Tr& t, const hkV* p, int n) { for (int i = n - 1; i >= 0; i--) tp(o[i], t, p[i]); }
static inline void tr4(hkV* o, const Tr t, const hkV* p, int n) { while (--n >= 0) tp(o[n], t, p[n]); }
static inline void tr5(hkV* o, const Tr t, const hkV* p, int n) { do { n--; tp(o[n], t, p[n]); } while (n > 0); }
'''
J=[]
for (a,l),(b,c),(d,k),(f,x) in itertools.product(enumerate(LL),enumerate(CC[:4]),enumerate(K[:1]),enumerate(E)):
  J.append((s[:i]+H2+'void Cp::ab(const Tr& t, float r, hkV* o) const { '+k+' '+c+' hkV z[2]; '+l+' '+x.replace('KK','k.q' if d==2 else 'k')+' }\n'+s[e:],(a,b,d,f)))
ev(J,out='hp/ju3',top=6); raw(open(S+'/hp/ju3.cpp').read(),n=0,m=50)
