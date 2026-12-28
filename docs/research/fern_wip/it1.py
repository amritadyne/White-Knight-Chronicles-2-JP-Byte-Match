from hv1 import *; from cds import *; import gmk,itertools
t=H()+'''
extern const V4 g_0120e230; extern const V4 g_0120e1d0; extern "C" float cosf_(float) __asm__("fn_00c8cb90");
static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, g_0120e1d0), h, r); return vec_sel(e, z, m); }
static inline V4 dt3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); }
struct Pr { u32 k; u32 pad; u64 v; }; struct Wrl { u32 a; };
struct Ph : RO { Wrl* m_8; u32 p[27]; Ar<Pr> m_78; void spl(const hkV& p, float tol) __asm__("fn_00e03230"); void ap(u32 k, const void* v) __asm__("fn_00e1fb9c");
  bool has(u32 k) const { for (int i = 0; i < m_78.n; i++) if (m_78.d[i].k == k) return true; return false; } };
struct La { virtual void a0(); virtual void a1(); virtual void a2(); }; struct Lb { virtual void b0(); virtual void b1(); virtual void b2(); };
struct Bo { void rl(La*) __asm__("fn_00df3ff4"); }; struct Pt { void rl(Lb*) __asm__("fn_00e017d0"); };
struct Ci { hkV m_0, m_10; float m_20, m_24, m_28, m_2c; hkV m_30; float m_40, m_44, m_48_, m_4c; Ph* m_48; float m_50; int m_54; float m_58, m_5c, m_60, m_64, m_68; int m_6c; hkBool m_70; };
struct Px : RO, La, Lb { hkV m_10; hkV m_20; Ph* m_30; float m_34, m_38; hkV m_40; float m_50, m_54, m_58, m_5c, m_60; int m_64; float m_68, m_6c, m_70; Ar<Pr> m_74; Ar<Pr> m_80; Ar<Bo*> m_8c; Ar<Pt*> m_98; float m_a4, m_a8; int m_ac; hkBool m_b0;
  Px(const Ci& c); virtual ~Px(); virtual void a0(); virtual void b0(); void rfl(); void as(const Ci& c); };
inline void Px::rfl() { for (int i = 0; i < m_8c.n; i++) m_8c[i]->rl(this); m_8c.n = 0; for (int i = 0; i < m_98.n; i++) m_98[i]->rl(this); m_98.n = 0; }
inline void Px::as(const Ci& c) { c.m_48->addr(); if (m_30) m_30->remr(); m_10 = c.m_10; m_34 = c.m_20; m_38 = c.m_24; m_5c = c.m_28; m_50 = c.m_40; m_54 = c.m_44; m_58 = c.m_4c; m_30 = c.m_48; m_60 = c.m_50; m_64 = c.m_54; m_68 = c.m_58; m_6c = c.m_5c; m_70 = c.m_60; m_a4 = cosf_(c.m_64); m_a8 = c.m_68; m_ac = c.m_6c; m_b0 = c.m_70;
  { V4 u = c.m_30.q; const V4 z = {0,0,0,0}; m_40.q = vec_madd(u, vec_splat(isq(dt3(u, u)), 0), z); } }
Px::Px(const Ci& c) : m_30(0) { as(c); if (m_30->m_8) m_30->spl(c.m_0, m_58 + m_5c); m_20.zero(); rfl(); m_74.n = 0; if (!m_30->has(4864)) m_30->ap(4864, this); }
// as ._ZN2PxC1ERK2Ci 00efabf0
'''.replace('Ph* m_48; float m_50;','Ph* m_48; u32 pad_; float m_50;').replace('m_44, m_48_, m_4c; Ph* m_48; u32 pad_;','m_44, m_48_, m_4c; Ph* m_48; u32 pad_;')
if __name__=='__main__': go('00efabf0',t,w=170,m=90)
