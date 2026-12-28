from hv1 import *
t1=H('01057264','01057354','010572f4','010571c4',11).replace(K,'void ss2(int k, const T& v) { const int o = n; if (k > o) { rv(k); for (int i = o; i < k; i++) d[i] = v; } n = k; } '+K)+'''
struct Q { int x; }; struct P2 { int p[4]; int m_16, m_20; }; struct P1 { int m_0; P2* m_4; };
struct Sc : RO { float m_8, m_12; Ar<s8> m_16, m_28; P1* m_40; Ar<u32> m_44; float m_56; Sc(P1* p); };
Sc::Sc(P1* p) : m_8(0.0f), m_12(-1.0f), m_40(p), m_56(-1.0f) { if (p) { m_16.rv(16); m_16.ss2(m_40->m_4->m_16, -1); m_28.rv(16); m_28.ss2(m_40->m_4->m_20, -1); } }
// as ._ZN2ScC1EP2P1 00f9a088
'''
t2=H()+'''
struct Hf : RO { int m_8; int m_12; int m_16, m_20; float m_24; hkBool m_28, m_29; hkV m_32, m_48, m_64, m_80; Hf(const Hf* p) : m_8(0), m_12(13) { }
 virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void s8(); virtual void s9(); virtual void s10(); virtual void s11(); virtual void s12(); virtual void s13(); virtual float h(int x, int z) const; virtual hkBool fl() const; };
struct Sh : RO { int m_8, m_12; Sh(int t) : m_8(0), m_12(t) {} };
struct SF : Hf { Ar<float> m_96; hkBool m_108; SF(const Hf* p); };
SF::SF(const Hf* p) : Hf(p) { m_16 = p->m_16; m_20 = p->m_20; m_29 = false; m_108 = p->fl(); m_32 = p->m_32; m_48 = p->m_48; m_64 = p->m_64; m_80 = p->m_80; m_24 = p->m_24;
  m_96.ss(m_16 * m_20); for (int z = 0; z < m_20; z++) for (int x = 0; x < m_16; x++) m_96[z * m_16 + x] = p->h(x, z); }
// as ._ZN2SFC1EPK2Hf 00de1b38
'''
t3=H()+'''
struct Aa { hkV a, b; }; struct Tr; extern const Tr g_id;
struct Sh : RO { int m_8, m_12; virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void ab(const Tr& t, float tol, Aa& o) const; };
struct Ct { Ct() {} virtual ~Ct() {} virtual int num() const = 0; virtual u32 first() const = 0; virtual u32 next(u32 k) const = 0; virtual int s5(); virtual const Sh* get(u32 k, void* buf) const = 0; };
struct Mo { void bd(const Aa& a, const Ct& c) __asm__("fn_00ec8b80"); };
struct CX : RO, Ct { Ar<u32> m_12; const Ar<u32>* m_24; CX(Mo* m, const Ct* c, const Ar<u32>& k); virtual int num() const; virtual u32 first() const; virtual u32 next(u32 k) const; virtual const Sh* get(u32 k, void* buf) const; };
static inline V4 mn(V4 a, V4 b) { return vec_min(a, b); }
CX::CX(Mo* m, const Ct* c, const Ar<u32>& k) { if (k.n == 0) return; char buf[256] __attribute__((aligned(16))); Aa a; const Sh* s = c->get(k[0], buf); s->ab(g_id, 0.05f, a);
  for (int i = 1; i < k.n; i++) { Aa b; const Sh* s2 = c->get(k[i], buf); s2->ab(g_id, 0.05f, b); a.a.q = vec_min(a.a.q, b.a.q); a.b.q = vec_max(a.b.q, b.b.q); }
  m_24 = &k; m->bd(a, *this); m_24 = 0; }
// as ._ZN2CXC1EP2MoPK2CtRK2ArIjE 00dda438
'''
if __name__=='__main__':
  go('00f9a088',t1,perms()); go('00de1b38',t2,perms()); go('00dda438',t3,perms())
