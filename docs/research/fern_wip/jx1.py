from hv1 import *; from hpre import H; from cds import cds
A=H()+'''static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; } typedef vector unsigned int U4;
static inline V4 sp(float f) { union { float f[4]; V4 q; } m; m.f[0] = f; return vec_splat(m.q, 0); }
extern const V4 k1; extern const U4 km, kn, kw; typedef vector unsigned char B4; extern const B4 pa, pb;
static inline V4 rc(V4 v) { const V4 e = vec_re(v); return vec_madd(vec_nmsub(e, v, k1), e, e); }
'''
T=[('00e896cc',A+'''struct Q { V(20) virtual void v(const hkV& a, hkV& b); int pad[3]; hkV m_16, m_32, m_48, m_64, m_80, m_96, m_112, m_128; void f(const hkV& a, hkV& o); };
void Q::f(const hkV& a, hkV& o) { hkV n, r; n.q = vec_sub(ZERO(), a.q); v(n, r); m_64.q = vec_add(m_64.q, r.q); m_80.q = vec_add(m_64.q, rc(vec_sel(m_96.q, k1, km))); m_112.q = vec_add(m_112.q, r.q); m_128.q = vec_add(m_112.q, rc(vec_sel(m_96.q, k1, km))); o.q = vec_sub(ZERO(), r.q); }
// as ._ZN1Q1fERK3hkVRS0_ 00e896cc
'''.replace('V(20)',' '.join('virtual void w%d();'%i for i in range(20)).replace('w0()','w0()')),[('i',('vec_sel(m_96.q, k1, km)','vec_sel(m_96.q, one, km)'),('hkV n, r;','hkV n, r; const V4 one = k1;')),('d',('virtual void w0();','virtual void w0(); virtual void wx();'))]),
('00e89540',A+'''struct Q { hkV m_0, m_16, m_32, m_48, m_64, m_80, m_96, m_112, m_128, m_144; void f(const hkV& a, const hkV& b, const hkV& c); };
static inline void ms(hkV& o, float f) { union { float f[4]; V4 q; } m; m.f[0] = f; const V4 s = vec_splat(m.q, 0); o.q = vec_madd(o.q, s, ZERO()); }
static inline void sel0(hkV& o) { o.q = vec_sel(o.q, ZERO(), kw); }
void Q::f(const hkV& a, const hkV& b, const hkV& c) { m_112 = a; m_128 = b; m_144 = c; m_64 = a; hkV d; d.q = vec_sub(m_48.q, m_32.q); { hkV e = d; ms(e, 0.0625f); m_80.q = vec_add(m_64.q, e.q); } float* const x = (float*)&d; hkV i; { float* const y = (float*)&i; y[0] = 1.0f / x[0]; y[1] = 1.0f / x[1]; y[2] = 1.0f / x[2]; ((int*)y)[3] = 0; } ms(i, 16.0f); m_96 = i; sel0(m_96); sel0(m_64); sel0(m_80); }
// as ._ZN1Q1fERK3hkVS2_S2_ 00e89540
''',[]),
('00f03e80',A+'''struct Q { hkV m_0, m_16, m_32, m_48; void f(float dt, const hkV& a, const hkV& qa, const hkV& b, const hkV& qb); };
static inline void ms(hkV& o, const hkV& i, float f) { union { float f[4]; V4 q; } m; m.f[0] = f; const V4 s = vec_splat(m.q, 0); o.q = vec_madd(i.q, s, ZERO()); }
static inline void mi(hkV& r, const hkV& q, const hkV& p) { const V4 a = q.q, b = p.q; V4 d = vec_madd(b, a, ZERO()); d = vec_add(d, vec_sld(d, d, 8)); d = vec_add(d, vec_sld(d, d, 4)); d = vec_splat(d, 0); V4 x = vec_madd(vec_perm(a, a, pa), vec_perm(b, b, pb), ZERO()); x = vec_nmsub(vec_perm(a, a, pb), vec_perm(b, b, pa), x); x = vec_nmsub(q.q, vec_splat(b, 3), x); x = vec_madd(p.q, vec_splat(a, 3), x); r.q = vec_sel(x, d, kw); }
void Q::f(float dt, const hkV& a, const hkV& qa, const hkV& b, const hkV& qb) { m_0 = a; m_32.q = vec_sub(b.q, a.q); ms(m_32, m_32, dt); m_16 = qa; hkV d; mi(d, qa, qb); ms(m_48, d, dt + dt); if (((float*)&d)[3] < 0.0f) m_48.q = vec_sub(ZERO(), m_48.q); }
// as ._ZN1Q1fEfRK3hkVS2_S2_S2_ 00f03e80
''',[])]
for a,t,v in T:
  try: go(a,t,v,sh=0,m=0)
  except Exception as e: print(a,str(e)[:300])
