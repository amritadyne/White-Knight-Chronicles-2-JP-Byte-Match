from hv1 import *; from oclimb import *
s=open(S+'/hp/jx2.cpp').read(); init('00f03e80',s); gmk.Y='_ZN1Q1fERK3hkVS2_S2_S2_f'
i=s.index('static inline void mi('); 
def mk(q): return s[:i]+'union UF { float f[4]; V4 q; };\nvoid Q::f(const hkV& a_, const hkV& qa, const hkV& b_, const hkV& qb, float dt) { '+' '.join(q)+' }\n// as ._ZN1Q1fERK3hkVS2_S2_S2_f 00f03e80\n'
st=['hkV r;','UF t2;','UF t1;','m_0 = a_;','hkV& v = m_32;','v.q = vec_sub(b_.q, a_.q);','t1.f[0] = dt;','const V4 s1 = vec_splat(t1.q, 0);','v.q = vec_madd(v.q, s1, ZERO());','m_16 = qa;',
'const V4 a = qa.q;','const V4 b = qb.q;','const V4 a1 = vec_perm(a, a, pa);','const V4 b1 = vec_perm(b, b, pb);','V4 x = vec_madd(a1, b1, ZERO());','V4 d = vec_madd(b, a, ZERO());','t2.f[0] = dt + dt;','const V4 a2 = vec_perm(a, a, pb);','const V4 b2 = vec_perm(b, b, pa);','x = vec_nmsub(a2, b2, x);','const V4 bw = vec_splat(b, 3);','const V4 aw = vec_splat(a, 3);','x = vec_nmsub(qa.q, bw, x);','x = vec_madd(qb.q, aw, x);','const V4 d1 = vec_sld(d, d, 8);','d = vec_add(d, d1);','const V4 d2 = vec_sld(d, d, 4);','d = vec_add(d, d2);','d = vec_splat(d, 0);','r.q = vec_sel(x, d, kw);','hkV& w = m_48;','const V4 s2 = vec_splat(t2.q, 0);','w.q = vec_madd(r.q, s2, ZERO());','if (((float*)&r)[3] < 0.0f) w.q = vec_sub(ZERO(), w.q);']
r=climb(mk,st,100,int(sys.argv[1]),'hp/jx3_'+sys.argv[1]); raw(r,n=0,m=60)
