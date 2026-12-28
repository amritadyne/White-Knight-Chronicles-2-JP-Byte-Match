from hv1 import *; from pm import PM as A
T=[('00c894f0',A+'''static inline float ab(float x) { return __builtin_fabsf(x); }
hkBool f_(const M3& m, float t) { if (ab(m.a.len2() - 1.0f) > t) return false; if (ab(m.b.len2() - 1.0f) > t) return false; if (ab(m.c.len2() - 1.0f) > t) return false; W c; c.crs(m.a, m.b); return c.eq3(m.c, t); }
// as ._Z2f_RK2M3f 00c894f0
'''),('00cc0ca4',A+'''static inline void set3(W& w, float a, float b, float c) { UF& u = *(UF*)&w; u.f[0] = a; u.f[1] = b; u.f[2] = c; u.i[3] = 0; }
int f_(const M3& m, float t) { M3 r; set3(r.a, m.a.at(0), m.b.at(0), m.c.at(0)); set3(r.b, m.a.at(1), m.b.at(1), m.c.at(1)); set3(r.c, m.a.at(2), m.b.at(2), m.c.at(2)); return m.a.eq3(r.a, t) && m.b.eq3(r.b, t) && m.c.eq3(r.c, t); }
// as ._Z2f_RK2M3f 00cc0ca4
'''),('00d9fc18',A+'''hkBool f_(const W& a, const W& b, const W& c, float t) { W ab, cb; ab.sub(a, b); cb.sub(a, c); W n; n.crs(ab, cb); if (n.len2() < t) return true; W e, f; e.sub(b, a); f.sub(b, c); W m; m.crs(e, f); if (m.len2() < t) return true; W g; g.sub(c, b); const float x = ab.len2(), y = g.dot3(ab), z = g.len2(); UF u; u.i[0] = 0; return x * z - y * y == u.f[0]; }
// as ._Z2f_RK1WS1_S1_f 00d9fc18
'''),('00fd6de0',A+'''struct Bx { W a, b, c; }; static inline bool ge(V4 v) { const I4 z = vec_splat_s32(0); return !vec_any_ne((I4)vec_cmpgt(ZERO(), v), z) ; }
hkBool f_(const Bx& x, const Bx& y) { bool r = true; { const V4 d = vec_sub(y.a.q, x.a.q); if (vec_any_gt(ZERO(), d) && !vec_all_eq(d, ZERO()) && !vec_all_gt(d, ZERO())) r = false; } return r; }
// as ._Z2f_RK2BxS1_ 00fd6de0
'''),('00fc5218',A+'''struct Ov; struct Of { char p[8]; Ov* m_8; }; struct Ov { virtual void V00(); virtual void V01(); virtual void V02(); virtual void V03(); virtual void V04(); virtual void V05(); virtual void V06(); virtual void V07(); virtual int ty(); }; struct Sh { char p[12]; Ov* m_12; }; struct Ls { char p[16]; int m_16; }; struct Hd { char p[20]; Sh** m_20; char q[8]; int* m_32; char r[8]; Ls* m_44; void f(); };
extern "C" void stub_a(Ov*, Sh*, int) asm(".fn_01057534"); extern "C" void stub_b(Ov*, Sh*, int) asm(".fn_01057544");
void Hd::f() { const int n = m_44->m_16; for (int i = 0; i < n; i++) { const int k = m_32[i] - 1; if (k < 0) continue; Sh* s = m_20[k]; if (!s) continue; Ov* o = s->m_12; if (!o) continue; switch (o->ty()) { case 2: stub_a(o, s, 0); break; case 7: stub_b(o, s, 0); break; } } }
// as ._ZN2Hd1fEv 00fc5218
''')]
for a,t in T:
  try: go(a,t,[],sh=0,m=0)
  except BaseException as e: print(a,str(e)[:300])
