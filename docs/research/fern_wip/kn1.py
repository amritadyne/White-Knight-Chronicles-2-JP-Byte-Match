from hv1 import *; from pm import PM as A; import itertools
s=A+'''static inline V4 dup(V4 d) { return vec_splat(hsum(d), 0); }
QF
struct Q { W m_0, m_16, m_32, m_48; void f(const W& a, const W& qa, const W& b, const W& qb, float dt); };
void Q::f(const W& a, const W& qa, const W& b, const W& qb, float dt) { BODY }
// as ._ZN1Q1fERK1WS2_S2_S2_f 00f03e80
'''
init('00f03e80',s.replace('QF','').replace('BODY','')); J=[]
c='c.crs(%s, %s);'
QF=[]
for o in range(3):
  p=['W c; c.crs(a, b); V4 x = c.q;','const V4 d = vec_madd(b.q, a.q, ZERO());']; p=p if o==0 else p[::-1]
  for n in range(4):
    z=['x = vec_nmsub(a.q, vec_splat(b.q, 3), x); x = vec_madd(b.q, vec_splat(a.q, 3), x);','const V4 bw = vec_splat(b.q, 3), aw = vec_splat(a.q, 3); x = vec_nmsub(a.q, bw, x); x = vec_madd(b.q, aw, x);','x = vec_madd(b.q, vec_splat(a.q, 3), vec_nmsub(a.q, vec_splat(b.q, 3), x));','const V4 aw = vec_splat(a.q, 3); const V4 bw = vec_splat(b.q, 3); x = vec_nmsub(a.q, bw, x); x = vec_madd(b.q, aw, x);'][n]
    for D in ('dup(d)','hsum(d)'):
      QF.append('inline void qi(W& o, const W& a, const W& b) { '+' '.join(p)+' '+z+' o.q = vec_sel(x, %s, kw); }'%D)
B=[]
for m16 in range(2):
  for dl in ('m_32.sub(b, a); m_32.mul(m_32, dt);','W& v = m_32; v.sub(b, a); v.mul(v, dt);'):
    for t in ('m_48.mul(r, dt + dt);','m_48.mul(r, dt * 2.0f);','W& w = m_48; w.mul(r, dt + dt);'):
      for ng in ('if (r.at(3) < 0.0f) { W z; z.zero(); T.sub(z, T); }','if (r.at(3) < 0.0f) T.q = vec_sub(ZERO(), T.q);','if (r.at(3) < 0.0f) { const V4 z = ZERO(); T.q = vec_sub(z, T.q); }'):
        tt='w' if 'W& w' in t else 'm_48'
        b=['m_0 = a;',dl,'m_16 = qa;','W r; qi(r, qa, qb);',t,ng.replace('T',tt)]
        if m16: b=['m_0 = a;','m_16 = qa;',dl]+b[3:]
        B.append(' '.join(b))
J=[(s.replace('QF',q).replace('BODY',b),(i,j)) for (i,q),(j,b) in itertools.product(enumerate(QF),enumerate(B))]
print(len(J)); ev(J,out='hp/kn1',top=6); raw(open(S+'/hp/kn1.cpp').read(),n=0,m=50)
