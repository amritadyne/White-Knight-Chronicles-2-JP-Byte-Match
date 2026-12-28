from hv1 import *; from pm import PM2 as A; import itertools
NM=['inline void nrm() { const V4 l = hsum(vec_madd(q, q, ZERO())); q = vec_madd(q, vec_splat(isq(l), 0), ZERO()); }']
s=A+'''static inline void nrm(W& v) { muls(v, v, vec_splat(isq(hd(v, v)), 0)); }
struct RC { u32 z[8]; Tf4 a; Tf4 b; u32 k[4]; M3 m; void sb(const W& pa, const W& pb, const W& qa, const W& qb, const W& ta, const W& tb); };
S1
void RC::sb(const W& pa, const W& pb, const W& qa, const W& qb, const W& ta, const W& tb) { BODY }
// as ._ZN2RC2sbERK1WS2_S2_S2_S2_S2_ 00ded3d8
'''
init('00ded3d8',s.replace('BODY','').replace('S1','')); J=[]
s=s.replace(' pa,',' xa,').replace(' pb,',' xb,').replace('pa_','pa_')
O=[0,1]
S1=['t.c0 = ta; nrm(t.c0); t.col(1) = qa; nrm(t.col(1)); t.col(2).crs(t.c0, t.col(1)); t.col(3) = xa; ','W& x = t.c0; W& y = t.col(1); W& z = t.col(2); x = ta; nrm(x); y = qa; nrm(y); z.crs(x, y); t.col(3) = xa; ','t.c0 = ta; nrm(t.c0); t.c1 = qa; nrm(t.c1); t.c2.crs(t.c0, t.c1); t.c3 = xa; ','{ W& x = t.c0; x = ta; nrm(x); } { W& y = t.col(1); y = qa; nrm(y); } t.col(2).crs(t.c0, t.col(1)); t.col(3) = xa; ']
CP=['m = (const M3&)b; ','m.a = b.c0; m.b = b.c1; m.c = b.c2; ','m.a = b.c0; m.col(1) = b.col(1); m.col(2) = b.col(2); ','{ const V4 x = b.c0.q, y = b.col(1).q, z = b.col(2).q; m.a.q = x; m.col(1).q = y; m.col(2).q = z; } ','{ const M3& o = (const M3&)b; m.a = o.a; m.col(1) = o.col(1); m.col(2) = o.col(2); } ']
F=['static inline void s1(Tf4& t, const W& xa, const W& qa, const W& ta) { %s }']
for (a,x),(b,c),p in itertools.product(enumerate(S1),enumerate(CP),range(3)):
  h=F[0]%x; bd='s1(a, xa, qa, ta); s1(b, xb, qb, tb); '
  if p==1: bd=x.replace('t.','a.').replace('qa','qa')+x.replace('t.','b.').replace('ta;','tb;').replace('qa','qb').replace('xa','xb'); 
  if p==1 and 'W& x = ' in x: bd='{ '+bd.replace('t.col(3)','a.col(3)'); bd=bd.replace(x.replace('t.','b.')[:8],'} { '+x.replace('t.','b.')[:8]) if 0 else 's1(a, xa, qa, ta); s1(b, xb, qb, tb); '
  if p==2: h='static inline void s1(M3& t, const W& qa, const W& ta) { %s }'%x.replace('t.c0','t.a').replace('t.c1','t.b').replace('t.c2','t.c').replace('t.col(3) = xa; ','').replace('t.c3 = xa; ',''); bd='s1((M3&)a, qa, ta); a.col(3) = xa; s1((M3&)b, qb, tb); b.col(3) = xb; '
  J.append((s.replace('S1',h).replace('BODY',bd+c),(a,b,p)))
print(len(J)); ev(J,out='hp/kz1',top=5); raw(open(S+'/hp/kz1.cpp').read(),n=0,m=60)
