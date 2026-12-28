from hv1 import *; from cds import *
t=H()+'''
struct Sh : RO { u32 m_8; int m_c; }; struct Sp : Sh { float m_r; int p1, p2, p3; Sp(float r) __asm__("fn_00d93058"); virtual ~Sp() {} };
struct Msp : Sh { int m_n; int p[3]; hkV m_s[8]; };
struct Tr { hkV c0, c1, c2, t; }; struct Sw { V4 c0, c1, r0, r1, cl; Sw(const Sw& o) { __builtin_memcpy(this, &o, 80); } };
struct Mo { Tr t; Sw s; hkV d; float r, l, a; u8 x, y, z; };
struct Cd { const Sh* m_s; u32 m_k; const void* m_m; const Cd* m_p; Cd(const Cd* p, const void* m) : m_m(m), m_p(p) {} const Mo* mo() const { return (const Mo*)m_m; } void set(const Sh* s, u32 k) { m_s = s; m_k = k; } };
struct In; struct CA; struct Mg; typedef CA* (*Fn)(const Cd&, const Cd&, const In&, Mg*);
struct Af { Fn f; int p[4]; };
struct Di : RO { int m_8; int pad[101]; u8 m_a[32][32]; u8 m_b[32][32]; Af m_f[64]; 
  Fn fn(int a, int b, bool p) const { if (p) return m_f[m_b[a][b]].f; return m_f[m_a[a][b]].f; } };
struct In { const Di* m_d; int p[19]; int m_pr; CA* na(const Cd& a, const Cd& b, Mg* m) const { return m_d->fn(a.m_s->m_c, b.m_s->m_c, m_pr != 0)(a, b, *this, m); } };
struct CA : RO { Mg* m_g; CA(Mg* g) : m_g(g) {} virtual ~CA() {} virtual void c0(); };
struct Kp { u32 k; CA* a; };
template <class T, int N> struct Ai : Ar<T> { T b[N]; Ai() { this->d = b; this->n = 0; this->c = 0x80000000 | N; } T& xu() { const int o = this->n; this->n = o + 1; return this->d[o]; } };
static inline void rot(hkV& o, const Tr& t, const hkV& v) { const V4 z = {0,0,0,0}; V4 r = vec_madd(vec_splat(v.q, 0), t.c0.q, z); r = vec_madd(vec_splat(v.q, 1), t.c1.q, r); o.q = vec_madd(vec_splat(v.q, 2), t.c2.q, r); }
struct M : CA { Ai<Kp, 4> m_c; M(const Cd& a, const Cd& b, const In& in, Mg* g); virtual void c0(); };
extern const float g_r __asm__("lbl_x");
M::M(const Cd& a, const Cd& b, const In& in, Mg* g) : CA(g) {
  const Msp* const s = (const Msp*)a.m_s; const int n = s->m_n; m_c.rv(n);
  Sp sp(1.0f); Mo ms = *a.mo(); Cd nb(&a, &ms);
  for (int i = 0; i < n; i++) { hkV v; rot(v, ms.t, s->m_s[i]); const Mo* const m = a.mo();
    ms.t.t.q = vec_add(m->t.t.q, v.q); ((hkV&)ms.s.c0).q = vec_add(m->s.c0, v.q); ((hkV&)ms.s.c1).q = vec_add(m->s.c1, v.q);
    sp.m_r = ((const float*)&s->m_s[i])[3]; nb.set(&sp, i);
    Kp& k = m_c.xu(); CA* const c = in.na(nb, b, g); k.k = i; k.a = c; } }
// as ._ZN1MC1ERK2CdS2_RK2InP2Mg 00dc2200
'''
if __name__=='__main__': go('00dc2200',t,w=190,m=60)
