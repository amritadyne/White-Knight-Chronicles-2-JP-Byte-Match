from hv1 import *; from hpre import H; from cds import cds
A=H()+'''static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; } typedef vector unsigned int U4;
extern const U4 kw;
struct Q { hkV m_0, m_16, m_32, m_48, m_64, m_80, m_96, m_112, m_128, m_144; void f(const hkV& a, const hkV& b, const hkV& c); };
static inline void ms(hkV& o, float f) { union { float f[4]; V4 q; } m; m.f[0] = f; const V4 s = vec_splat(m.q, 0); o.q = vec_madd(o.q, s, ZERO()); }
static inline void am(hkV& o, const hkV& a, const hkV& b, float f) { union { float f[4]; V4 q; } m; m.f[0] = f; const V4 s = vec_splat(m.q, 0); o.q = vec_add(a.q, vec_madd(b.q, s, ZERO())); }
static inline void sel0(hkV& o) { o.q = vec_sel(o.q, ZERO(), kw); }
static inline void st4(hkV& o, float a, float b, float c) { union { float f[4]; int i[4]; V4 q; } u; u.f[0] = a; u.f[1] = b; u.f[2] = c; u.i[3] = 0; o.q = u.q; }
void Q::f(const hkV& a, const hkV& b, const hkV& c) { m_112 = a; m_128 = b; m_144 = c; hkV &x = m_64, &y = m_80, &w = m_96; x = a; hkV d; d.q = vec_sub(m_48.q, m_32.q); am(y, x, d, 0.0625f); const float *px = (float*)&d; const float &d0 = px[0], &d1 = px[1], &d2 = px[2]; hkV i; st4(i, 1.0f / d0, 1.0f / d1, 1.0f / d2); ms(i, 16.0f); w = i; sel0(w); sel0(x); sel0(y); }
// as ._ZN1Q1fERK3hkVS2_S2_ 00e89540
'''
r=cds('00e89540',A,[('w','ms(i, 16.0f); w = i; sel0(w);',['ms(i, 16.0f); w.q = vec_sel(i.q, ZERO(), kw);','{ union { float f[4]; V4 q; } m; m.f[0] = 16.0f; const V4 s = vec_splat(m.q, 0); w.q = vec_sel(vec_madd(i.q, s, ZERO()), ZERO(), kw); }']),
('d','const float *px = (float*)&d; const float &d0 = px[0], &d1 = px[1], &d2 = px[2];',['const float &d0 = ((float*)&d)[0], &d1 = ((float*)&d)[1], &d2 = ((float*)&d)[2];','struct F3 { float a, b, c; }; const F3& pp = *(F3*)&d; const float &d0 = pp.a, &d1 = pp.b, &d2 = pp.c;','struct F3 { float a, b, c; }; const F3& pp = *(F3*)&d; const float &d0 = (&pp.a)[0], &d1 = (&pp.a)[1], &d2 = (&pp.a)[2];']),
('o','m_112 = a; m_128 = b; m_144 = c; hkV &x = m_64, &y = m_80, &w = m_96; x = a;',['m_112 = a; m_128 = b; m_144 = c; hkV &w = m_96, &y = m_80, &x = m_64; x = a;','hkV &x = m_64, &y = m_80, &w = m_96; m_112 = a; m_128 = b; m_144 = c; x = a;']),
('am','o.q = vec_add(a.q, vec_madd(b.q, s, ZERO()));',['const V4 z = vec_madd(b.q, s, ZERO()); o.q = vec_add(a.q, z);']),
('st','u.f[0] = a; u.f[1] = b; u.f[2] = c; u.i[3] = 0;',['u.i[3] = 0; u.f[1] = b; u.f[2] = c; u.f[0] = a;','u.f[1] = b; u.f[2] = c; u.f[0] = a; u.i[3] = 0;'])],secs=90,out='hp/jy2'); raw(r,n=0,m=60)
