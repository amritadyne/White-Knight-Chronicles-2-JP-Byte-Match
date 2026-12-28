from hv1 import *; import itertools
s=open(S+'/hp/ju2a.cpp').read(); init('00d8b37c',s)
i=s.index('void Cp::ab('); e=s.index('// as')
s=s.replace('struct Tr { hkV a, b, c, d;','struct Tr { hkV a, b, c, d; Tr() {} Tr(const Tr& t) { CPY }')
i=s.index('void Cp::ab('); e=s.index('// as')
CP=['for (int i = 0; i < 4; i++) (&a)[i] = (&t.a)[i];','hkV* const d_ = &a; const hkV* const s_ = &t.a; for (int i = 0; i < 4; i++) d_[i] = s_[i];','a = t.a; b = t.b; c = t.c; d = t.d;','for (int i = 0; i < 3; i++) (&a)[i] = (&t.a)[i]; d = t.d;']
FN=['static inline void tr2(hkV* o, const Tr t, const hkV* p, int n) { %s }','static inline void tr2(hkV* o, const Tr& t0, const hkV* p, int n) { const Tr t(t0); %s }','static inline void tr2(hkV* o, const Tr& t0, const hkV* p, int n) { const Tr tt(t0); const Tr& t = tt; %s }']
LP=['for (int i = 1; i >= 0; i--) tp(o[i], t, p[i]);','for (int i = 0; i < 2; i++) tp(o[i], t, p[i]);','for (int i = n - 1; i >= 0; i--) tp(o[i], t, p[i]);','tp(o[1], t, p[1]); tp(o[0], t, p[0]);','while (--n >= 0) tp(o[n], t, p[n]);','do { --n; tp(o[n], t, p[n]); } while (n > 0);']
E=['o[0].q = vec_sub(vec_min(z[0].q, z[1].q), KK); o[1].q = vec_add(vec_max(vec_sld(z[0].q, z[0].q, 0), z[1].q), KK);']
K=['const V4 k = sp(m_16 + r); hkV z[2]; tr2(z, t, &m_32, 2);','hkV z[2]; tr2(z, t, &m_32, 2); const V4 k = sp(m_16 + r);','V4 k; { k = sp(m_16 + r); } hkV z[2]; { tr2(z, t, &m_32, 2); }']
tps=[('static inline void tp(hkV& o, const Tr& t,','static inline void tp(hkV& o, const Tr& t,')]
J=[]
for (a,c),(b,f),(d,l),(x,k) in itertools.product(enumerate(CP),enumerate(FN),enumerate(LP),enumerate(K)):
  J.append((s[:i].replace('CPY',c)+f%l+'\nvoid Cp::ab(const Tr& t, float r, hkV* o) const { '+k+' '+E[0].replace('KK','k')+' }\n'+s[e:],(a,b,d,x)))
ev(J,out='hp/ju4',top=6); raw(open(S+'/hp/ju4.cpp').read(),n=0,m=50)
j=[x[1] for x in J].index((0,1,0,0)); open(S+'/hp/ju4b.cpp','w').write(J[j][0]); from gmk import *
print(';'.join(x for x in O_(J[j][0])))
