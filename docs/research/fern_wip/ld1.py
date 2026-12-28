from hv1 import *; from pm import PM2 as A; import itertools,random
s=A+'''template <class T> struct As { T* d; int n; int c; As(T* p, int s, int k) : d(p), n(s), c(k | 0x80000000) {} };
struct R0 { virtual ~R0(); u16 a, m_6; R0() : m_6(1) {} }; struct R1 : R0 { int m_8, m_12; R1(int t) : m_8(0), m_12(t) {} virtual ~R1(); }; struct R2 : R1 { float m_16; R2(int t, float r) : R1(t), m_16(r) {} virtual ~R2(); };
struct R3 : R2 { W m_32, m_48; As<char> m_64; int m_76; As<char> m_80; int m_92; R3(char* v, int n, char* p, int np, const Aa& a, float r); virtual ~R3(); };
static inline void sm(W& o, float f) { SM }
R3::R3(char* v, int n, char* p, int np, const Aa& a, float r) : R2(6, r), m_64(v, (n + 3 & ~3) / 4, (n + 3 & ~3) / 4), m_76(n), m_80(p, np, np), m_92(0) { BD }
// as ._ZN2R3C1EPciS0_iRK2Aaf 00d8e31c
'''
init('00d8e31c',s.replace('BD','').replace('SM','')); J=[]
SM=['o.mul(o, f);','o.q = vec_madd(o.q, sp(f), ZERO());','muls(o, o, sp(f));','UF u; u.f[0] = f; const V4 k = vec_splat(u.q, 0); o.q = vec_madd(o.q, k, ZERO());','W k; k.at(0) = f; o.q = vec_madd(o.q, vec_splat(k.q, 0), ZERO());','const V4 k = sp(f); muls(o, o, k);','const V4 k = sp(f); const V4 x = o.q; o.q = vec_madd(x, k, ZERO());']
B1=['m_32.sub(a.b, a.a); ','a.ha0(m_32); ','{ W x; x.sub(a.b, a.a); m_32 = x; } ']
B2=['m_48.add(a.a, a.b); ','m_48.add(a.b, a.a); ','a.ce0(m_48); ','{ W x; x.add(a.a, a.b); m_48 = x; } ']
H=['0.5f','h']
for (a,x),(b,y),(c,z),(d,h),e in itertools.product(enumerate(SM),enumerate(B1),enumerate(B2),enumerate(H),range(2)):
  bd=('const float h = 0.5f; ' if d else '')+y+'sm(m_32, %s); '%h+z+'sm(m_48, %s); '%h
  if e: bd=('const float h = 0.5f; ' if d else '')+'{ W& e = m_32; '+y.replace('m_32','e')+'sm(e, %s); } '%h+'{ W& c = m_48; '+z.replace('m_48','c')+'sm(c, %s); } '%h
  J.append((s.replace('SM',x).replace('BD',bd).replace('struct Aa { W a, b;','struct Aa { W a, b; inline void ha0(W& r) const { r.sub(b, a); } inline void ce0(W& r) const { r.add(a, b); }'),(a,b,c,d,e)))
print(len(J)); ev(J,out='hp/ld1',top=4); raw(open(S+'/hp/ld1.cpp').read(),n=0,m=60)
