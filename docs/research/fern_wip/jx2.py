from hv1 import *; from oclimb import *
s=open(S+'/hp/v_00f03e80.cpp').read(); init('00f03e80',s)
s=s.replace('void f(float dt, const hkV& a, const hkV& qa, const hkV& b, const hkV& qb);','void f(const hkV& a, const hkV& qa, const hkV& b, const hkV& qb, float dt);'); gmk.Y='_ZN1Q1fERK3hkVS2_S2_S2_f'
i=s.index('static inline void mi('); j=s.index('\n',i); 
def mk(body,H,fin):
  return s[:i]+'static inline void mi(hkV& r, const hkV& q, const hkV& p) { '+' '.join(body)+' }\n'+'static inline void su(hkV& o, const hkV& a, const hkV& b) { o.q = vec_sub(a.q, b.q); }\nvoid Q::f(const hkV& a, const hkV& qa, const hkV& b, const hkV& qb, float dt) { '+H+' '+fin+' }\n// as ._ZN1Q1fERK3hkVS2_S2_S2_f 00f03e80\n'
st=['const V4 a = q.q;','const V4 b = p.q;','V4 d = vec_madd(b, a, ZERO());','const V4 a1 = vec_perm(a, a, pa);','const V4 b1 = vec_perm(b, b, pb);','V4 x = vec_madd(a1, b1, ZERO());','const V4 a2 = vec_perm(a, a, pb);','const V4 b2 = vec_perm(b, b, pa);','x = vec_nmsub(a2, b2, x);','const V4 bw = vec_splat(b, 3);','const V4 aw = vec_splat(a, 3);','x = vec_nmsub(q.q, bw, x);','x = vec_madd(p.q, aw, x);','const V4 d1 = vec_sld(d, d, 8);','d = vec_add(d, d1);','const V4 d2 = vec_sld(d, d, 4);','d = vec_add(d, d2);','d = vec_splat(d, 0);','r.q = vec_sel(x, d, kw);']
H=['m_0 = a; hkV& v = m_32; su(v, b, a); ms(v, v, dt); m_16 = qa;','m_0 = a; hkV& v = m_32; su(v, b, a); { union { float f[4]; V4 q; } m; m.f[0] = dt; const V4 s = vec_splat(m.q, 0); v.q = vec_madd(v.q, s, ZERO()); } m_16 = qa;']
F=['hkV d; mi(d, qa, qb); hkV& w = m_48; ms(w, d, dt + dt); if (((float*)&d)[3] < 0.0f) w.q = vec_sub(ZERO(), w.q);','hkV d; mi(d, qa, qb); hkV& w = m_48; const float d2 = dt + dt; ms(w, d, d2); if (((float*)&d)[3] < 0.0f) w.q = vec_sub(ZERO(), w.q);','const float d2 = dt + dt; hkV d; mi(d, qa, qb); hkV& w = m_48; ms(w, d, d2); if (((float*)&d)[3] < 0.0f) w.q = vec_sub(ZERO(), w.q);']
J=[(mk(st,h,f),(a,b)) for a,h in enumerate(H) for b,f in enumerate(F)]
R=ev(J,out='hp/jx2',top=6); a,b=min(R,key=lambda r:r[1])[2]
r=climb(lambda q:mk(q,H[a],F[b]),st,90,1,'hp/jx2c'); raw(r,n=0,m=60)
