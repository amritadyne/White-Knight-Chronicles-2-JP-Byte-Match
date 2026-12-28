from hv1 import *; from hpre import H; from cds import cds
A=H()+'''static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; } typedef vector unsigned int U4;
extern const V4 k1; extern const U4 km, kn, kw;
static inline void rcp(hkV& o, const hkV& a) { const V4 v = vec_sel(a.q, k1, km); const V4 e = vec_re(v); o.q = vec_madd(vec_nmsub(e, v, k1), e, e); }
static inline void ad(hkV& o, const hkV& a, const hkV& b) { o.q = vec_add(a.q, b.q); }
static inline void su(hkV& o, const hkV& a, const hkV& b) { o.q = vec_sub(a.q, b.q); }
struct Q { V(21) virtual void v(const hkV& a, hkV& b); int pad[3]; hkV m_16, m_32, m_48, m_64, m_80, m_96, m_112, m_128; void f(const hkV& a, hkV& o); };
void Q::f(const hkV& a, hkV& o) { hkV n, r; n.q = vec_sub(ZERO(), a.q); v(n, r); hkV& p = m_64; ad(p, p, r); hkV i; rcp(i, m_96); ad(m_80, p, i); hkV& u = m_112; ad(u, u, r); rcp(i, m_96); ad(m_128, u, i); o.q = vec_sub(ZERO(), r.q); }
// as ._ZN1Q1fERK3hkVRS0_ 00e896cc
'''.replace('V(21)',' '.join('virtual void w%d();'%i for i in range(21)))
r=cds('00e896cc',A,[('i','hkV i; rcp(i, m_96); ad(m_80, p, i);',['{ hkV i; rcp(i, m_96); ad(m_80, p, i); } hkV i;','rcp(m_80, m_96); ad(m_80, p, m_80); hkV i;']),
('rc','const V4 v = vec_sel(a.q, k1, km); const V4 e = vec_re(v); o.q = vec_madd(vec_nmsub(e, v, k1), e, e);',['const V4 one = k1; const V4 v = vec_sel(a.q, one, km); const V4 e = vec_re(v); o.q = vec_madd(vec_nmsub(e, v, one), e, e);','V4 v = a.q; v = vec_sel(v, k1, km); V4 e = vec_re(v); const V4 d = vec_nmsub(e, v, k1); e = vec_madd(d, e, e); o.q = e;','hkV v; v.q = vec_sel(a.q, k1, km); const V4 e = vec_re(v.q); o.q = vec_madd(vec_nmsub(e, v.q, k1), e, e);','const U4 m = km; const V4 one = k1; const V4 v = vec_sel(a.q, one, m); const V4 e = vec_re(v); o.q = vec_madd(vec_nmsub(e, v, one), e, e);']),
('n','n.q = vec_sub(ZERO(), a.q);',['hkV z; z.zero(); su(n, z, a);']),('e','o.q = vec_sub(ZERO(), r.q);',['hkV z1; z1.zero(); su(o, z1, r);']),
('nr','hkV n, r;',['hkV r, n;']),('ad','o.q = vec_add(a.q, b.q); }',['o.q = vec_add(b.q, a.q); }'])],secs=60,out='hp/jy1'); raw(r,n=0,m=60)
