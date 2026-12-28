from hv1 import *
t4=H()+'''
struct Aa { hkV a, b; }; struct Tr; extern const Tr g_id; extern const float g_t[4]; extern const V4 g_h;
struct Sh : RO { int m_8, m_12; Sh(int t) : m_8(0), m_12(t) {} virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void ab(const Tr& t, float tol, Aa& o) const; };
struct Cv : Sh { float m_16; Cv(int t, float r) : Sh(t), m_16(r) {} };
struct Ct { Ct() {} virtual ~Ct() {} virtual int num() const; virtual u32 first() const; virtual u32 next(u32 k) const; virtual int s5(); virtual const Sh* get(u32 k, void* buf) const; };
struct CL : Cv, Ct { float m_24; hkV m_32, m_48; hkBool m_64; Ar<const Cv*> m_68; CL(const Cv* const* p, int n); void cs2(); };
CL::CL(const Cv* const* p, int n) : Cv(22, 0.0f), m_24(0.05f) { m_68.ss(n); m_16 = p[0]->m_16; for (int i = 0; i < n; i++) { m_68[i] = p[i]; p[i]->addr(); } m_64 = true;
  Aa a; { union { V4 q; float f[4]; } u, v; u.f[0] = 3.40282e+38f; v.f[0] = -3.40282e+38f; a.a.q = vec_splat(u.q, 0); a.b.q = vec_splat(v.q, 0); }
  V4 mi = a.a.q, ma = a.b.q;
  for (int i = 0; i < m_68.size(); i++) { Aa b; m_68[i]->ab(g_id, 0.0f, b); mi = vec_min(mi, b.a.q); ma = vec_max(ma, b.b.q); }
  const V4 z = {0,0,0,0}; m_48.q = vec_madd(vec_add(mi, ma), g_h, z); m_32.q = vec_madd(vec_sub(ma, mi), g_h, z); }
// as ._ZN2CLC1EPKPK2Cvi 00de6108
'''
t5=H(cls=40).replace('TM->al','TM->al')+'''
struct Pa { s8 a, b; s16 c; u32 m_4; s16 m_8, m_10; u32 m_12, m_16; Pa(); };
extern const V4 g_z, g_i, g_sm, g_in;
struct Is { hkBool m_0, m_1; s16 m_2; void* m_4; s16 m_8, m_10; void* m_12; void* m_16; RO** m_20; int m_24; char p28; hkBool m_28, m_29; char x; hkV m_32, m_48; Is(RO* const* e, int n, const hkV& g); };
Is::Is(RO* const* e, int n, const hkV& g) : m_0(true), m_1(true), m_2(0), m_4(0), m_8(0), m_10(1), m_12(0), m_16(0), m_48(g) { 
  m_20 = (RO**)TM->al(n * 4, 40); }
// as ._ZN2IsC1EPKP2ROiRK3hkV 00d82aa8
'''
if __name__=='__main__': go('00de6108',t4,perms(),m=60)
