from hv1 import *; from hpre import H
src=open(S+'/jz1.py').read(); A=eval(src[src.index("A=H()+")+2:src.index("\nT=[(")])
A+='''extern const U4 kn, kw; extern const V4 kh;
static inline V4 sp(float f) { union { float f[4]; V4 q; } m; m.f[0] = f; return vec_splat(m.q, 0); }
'''
T=[('00feb868',A+'''struct SV { hkV a, b; }; struct It { char p[192]; char r[768]; }; struct So { char p[16]; int m_16; char q[108]; It* m_128; char q2[44]; SV* m_176; void f(SV* o); }; extern "C" void stub_mul(SV* o, const void* m, const SV* s) asm(".fn_010212D0");
void So::f(SV* o) { o[0].b.zero(); o[0].a.zero(); for (int i = 0; i < m_16; i++) { SV t; const SV& e = m_176[i]; stub_mul(&t, &m_128[i], &o[i]); t.a.q = vec_sub(e.a.q, t.a.q); t.b.q = vec_sub(e.b.q, t.b.q); stub_mul(&o[i + 1], m_128[i].r, &t); } }
// as ._ZN2So1fEP2SV 00feb868
'''),('00f7f010',A+'''struct Dm { u32 p; int n; u8 off; void set(u32 a, int s) { p = a & ~15; off = a & 15; n = (s + off + 15) & ~15; } }; struct Kk { char p[36]; int m_36, m_40; char q[20]; int m_64; char r[28]; int m_96, m_100, m_104; };
void f_(const Kk* k, u32 ix, int u, Dm* o, int n) { o[0].off = (u32)k & 15; o[0].p = (u32)k; o[0].n = 112; o[1].p = k->m_104; o[1].off = k->m_104 & 15; o[1].n = (k->m_64 + 15) & ~15; const int st = k->m_40; const int t = (k->m_36 + st - 1) / st; const int last = t - 1; u32 i = ix / st; o[2].set(k->m_104 + k->m_64 + i * k->m_96, i == last ? k->m_100 : k->m_96); i++; if (n == 4) { i = i % t; o[3].set(k->m_104 + k->m_64 + i * k->m_96, i == last ? k->m_100 : k->m_96); } }
// as ._Z2f_PK2KkjiP2Dmi 00f7f010
'''),('00df2d68',A+'''struct Ob; struct Wd { char p[805]; u8 m_805, m_806, m_807; }; struct Gd { char p[36]; u32 a : 20, fl : 2, b : 10; }; struct Dc { char p[8]; u8 m_8, m_9; u16 m_10a : 2, m_10b : 14; u16 m_12a : 2, m_12b : 14; }; struct Ob { char p[8]; Wd* m_8; char q[188]; Gd* m_200; char r[20]; Dc m_224; void f(); }; extern "C" void stub_act(Wd*, Gd*) asm(".fn_00E420B8");
void Ob::f() { Gd* g = m_200; if (g && g->fl) return; if (m_224.m_8 == 5) return; if (!m_8) return; Dc& d = m_224; *(u16*)((char*)&d + 12) = 0; *(u16*)((char*)&d + 10) = 0; stub_act(m_8, g); const u8 w = m_8->m_807, m = d.m_9; const u8 a = (w & 3) < (m & 3) ? ~m_8->m_805 : m_8->m_805; const u8 b = w < m ? ~m_8->m_806 : m_8->m_806; d.m_10a = a; d.m_12a = b; }
// as ._ZN2Ob1fEv 00df2d68
'''),('00d8e31c',A+'''struct Aa { hkV mn, mx; }; template <class T> struct Ar { T* d; int n; int c; Ar(T* p, int s, int k) : d(p), n(s), c(k | 0x80000000) {} };
struct R0 { virtual ~R0(); u16 a, m_6; R0() : m_6(1) {} }; struct R1 : R0 { int m_8, m_12; R1(int t) : m_8(0), m_12(t) {} virtual ~R1(); }; struct R2 : R1 { float m_16; R2(int t, float r) : R1(t), m_16(r) {} virtual ~R2(); };
struct R3 : R2 { hkV m_32, m_48; Ar<void> m_64; int m_76; Ar<void> m_80; int m_92; R3(void* v, int n, void* p, int np, const Aa& a, float r); virtual ~R3(); };
R3::R3(void* v, int n, void* p, int np, const Aa& a, float r) : R2(6, r), m_64(v, (n + 3) / 4, (n + 3) / 4), m_76(n), m_80(p, np, np), m_92(0) { m_32.q = vec_sub(a.mx.q, a.mn.q); m_32.q = vec_madd(m_32.q, sp(0.5f), ZERO()); m_48.q = vec_add(a.mn.q, a.mx.q); m_48.q = vec_madd(m_48.q, sp(0.5f), ZERO()); }
// as ._ZN2R3C1EPviS0_iRK2Aaf 00d8e31c
'''),('00decc38',A+'''struct Qu { hkV v; }; extern "C" void stub_aa(Qu* q, const hkV* a, float f) asm(".fn_00C8AB84"); struct Lm { char p[96]; hkV m_96, m_112, m_128; char q[140]; float m_284; void f(float a, float b); };
static inline V4 dot3(V4 a, V4 b) { const V4 d = vec_madd(a, b, ZERO()); V4 e = vec_add(d, vec_sld(d, d, 8)); e = vec_add(e, vec_sld(d, d, 4)); return vec_splat(e, 0); }
static inline void rot(hkV& o, const Qu& q_, const hkV& v_) { const V4 q = q_.v.q, v = v_.q; const V4 d = dot3(q, v); const V4 w = vec_splat(q, 3); const V4 c = crs(q, v); V4 r = vec_madd(v, vec_madd(w, w, kh), ZERO()); r = vec_madd(d, q, r); r = vec_madd(w, c, r); o.q = vec_add(r, r); }
void Lm::f(float a, float b) { const float m = (a + b) * 0.5f, e = (b - a) * 0.5f; Qu q; stub_aa(&q, &m_112, -m); rot(m_96, q, m_96); m_128.q = crs(m_112.q, m_96.q); m_284 = e; }
// as ._ZN2Lm1fEff 00decc38
'''),('00c8a870',A+'''struct Qs { V4 t, r, s; }; typedef vector int I4; extern const U4 sg;
static inline int le(V4 a, V4 b, float t) { const V4 d = vec_andc(vec_sub(a, b), (V4)sg); const U4 m = vec_or(kw, (U4)vec_cmpge(sp(t), d)); return vec_all_eq(m, (U4)vec_splat_s32(-1)); }
static inline int le4(V4 a, V4 b, float t) { const V4 d = vec_andc(vec_sub(a, b), (V4)sg); const U4 m = vec_or(kn, (U4)vec_cmpge(sp(t), d)); return vec_all_eq(m, (U4)vec_splat_s32(-1)); }
static inline float d4(V4 a, V4 b) { const V4 d = vec_madd(a, b, ZERO()); V4 e = vec_add(d, vec_sld(d, d, 8)); e = vec_add(e, vec_sld(e, e, 4)); union { V4 q; float f[4]; } u; u.q = e; return u.f[0]; }
hkBool f_(const Qs& a, const Qs& b, float t) { if (!le(a.t, b.t, t)) return false; if (!le(a.s, b.s, t)) return false; V4 q = a.r; const V4 p = b.r; union { int i; float f; } z; z.i = 0; if (d4(q, p) < z.f) q = vec_madd(q, sp(-1.0f), ZERO()); return le4(q, p, t) != 0; }
// as ._Z2f_RK2QsS1_f 00c8a870
''')]
for a,t in T:
  try: go(a,t,[],sh=0,m=0)
  except BaseException as e: print(a,str(e)[:300])
