from hv1 import *; from cds import *; from ia5 import vz
from hw5 import OPA
SHP='''struct Aa { hkV a, b; }; struct Tr; extern const Tr g_id; extern V4 g_h;
static inline V4 mul_(V4 a, V4 b) { const V4 z = {0,0,0,0}; return vec_madd(a, b, z); }
struct Sh : RO { int m_8, m_12; Sh(int t) : m_8(0), m_12(t) {} virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void ab(const Tr& t, float tol, Aa& o) const; };
'''
t1=vz(H(),'v')+SHP+'''
struct Ct { Ct() {} virtual ~Ct() {} virtual int num() const; virtual u32 first() const; virtual u32 next(u32 k) const; virtual int s5(); virtual const Sh* get(u32 k, void* buf) const; };
struct Cl : Sh, Ct { u32 m_20; Cl(int a, int b) __asm__("fn_00d80e70"); virtual void q0(); virtual void q1(); virtual void q2(); virtual void q3(); virtual void q4(); virtual void q5(); virtual void q6(); virtual void q7(); };
void arf(void* d, int n, int st) __asm__("fn_00c920b8");
struct Ci { const Sh* m_0; u32 m_4; int m_8; int m_12; };
struct Li : Cl { Ar<Ci> m_24; u16 m_36, m_38; int p40[2]; hkV m_48, m_64; u32 m_80[8]; Li(const Sh* const* p, int n, int pol); void up() { Aa a; m_24[0].m_0->ab(g_id, 0.0f, a); for (int i = 1; i < m_24.n; i++) { Aa b; m_24[i].m_0->ab(g_id, 0.0f, b); a.a.q = vec_min(a.a.q, b.a.q); a.b.q = vec_max(a.b.q, b.b.q); }
  m_64.q = mul_(vec_add(a.a.q, a.b.q), g_h); m_48.q = mul_(vec_sub(a.b.q, a.a.q), g_h); } void st(const Sh* const* p, int n, int pol) { m_24.ss(n); for (int i = 0; i < n; i++) { if (p[i]) { m_24[i].m_0 = p[i]; m_24[i].m_4 = 0; m_24[i].m_12 = n; m_24[i].m_8 = 0; } } if (pol == 1) arf(m_24.d, m_24.n, 16); up(); } };
Li::Li(const Sh* const* p, int n, int pol) : Cl(9, 0) { m_24.rv(4); st(p, n, pol); for (int i = 0; i < 8; i++) m_80[i] = (u32)-1; m_36 = 0; m_38 = 0; }
// as ._ZN2LiC1EPKPK2Shii 00d87da8
'''
t2=vz(H().replace('int cap() const','static void cpy(T* d, const T* s, int n) { for (int i = 0; i < n; i++) d[i] = s[i]; }\n  '+OPA+'\n  int cap() const'),'v')+SHP+'''
struct Sv { const float* m_0; int m_4, m_8; }; struct FV { float x[4], y[4], z[4]; } __attribute__((aligned(16)));
void gab(const float* p, int n, int st, Aa& o) __asm__("fn_00d9f428");
struct Cx : Sh { float m_16; hkV m_32, m_48; Ar<FV> m_64; int m_76; Ar<hkV> m_80; void* m_92; Cx(const Sv& v, const Ar<hkV>& pl, float r); void cv(const float* p, int st, int n) { m_76 = n; const int pn = (n + 3) & ~3; m_64.ss(pn / 4); const float* v = p; int i = 0; for (; i < n; i++) { m_64[i / 4].x[i & 3] = v[0]; m_64[i / 4].y[i & 3] = v[1]; m_64[i / 4].z[i & 3] = v[2]; v = (const float*)((const char*)v + st); }
  const float* l = (const float*)((const char*)v - st); for (; i < pn; i++) { m_64[i / 4].x[i & 3] = l[0]; m_64[i / 4].y[i & 3] = l[1]; m_64[i / 4].z[i & 3] = l[2]; } } };
Cx::Cx(const Sv& v, const Ar<hkV>& pl, float r) : Sh(6), m_16(r) { m_92 = 0; m_80 = pl; cv(v.m_0, v.m_8, v.m_4); Aa a; gab(v.m_0, v.m_4, v.m_8, a); m_32.q = mul_(vec_sub(a.b.q, a.a.q), g_h); m_48.q = mul_(vec_add(a.a.q, a.b.q), g_h); }
// as ._ZN2CxC1ERK2SvRK2ArI3hkVEf 00d8ff90
'''
if __name__=='__main__':
  go('00d87da8',t1,perms(),w=190,m=70); go('00d8ff90',t2,perms(),w=190,m=70)
