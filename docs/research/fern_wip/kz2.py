from hv1 import *; from pm import PM2 as A; import itertools
o0='static inline V4 one_() { const V4 z = {1.0f,1.0f,1.0f,1.0f}; return z; }'
o1='extern const float of_[4] __asm__("lbl_0120e1d0"); static inline V4 one_() { return *(const V4*)of_; }'; assert o0 in A
s=A+'''static inline void nrm(W& v) { NN }
struct RC { u32 z[8]; Tf4 a; Tf4 b; u32 k[4]; M3 m; void sb(const W& xa, const W& xb, const W& qa, const W& qb, const W& ta, const W& tb); };
S1
void RC::sb(const W& xa, const W& xb, const W& qa, const W& qb, const W& ta, const W& tb) { BODY }
// as ._ZN2RC2sbERK1WS2_S2_S2_S2_S2_ 00ded3d8
'''
init('00ded3d8',s.replace('BODY','').replace('S1','').replace('NN','')); J=[]
NN=['muls(v, v, vec_splat(isq(hd(v, v)), 0)); ','const V4 l = hd(v, v); v.q = vec_madd(v.q, vec_splat(isq(l), 0), ZERO()); ']
CP=['m.a = b.c0; m.col(1) = b.col(1); m.col(2) = b.col(2); ','{ const M3& o = (const M3&)b; m.a = o.a; m.col(1) = o.col(1); m.col(2) = o.col(2); } ','m.st((const M3&)b); ']
X=[]
A0=['T.a','T.col(0)']; A1=['T.col(1)','T.b']; A2=['T.col(2)','T.c']
OD=['a = ta;nrm a;b = qa;nrm b;cross','a = ta;b = qa;nrm a;nrm b;cross','b = qa;nrm b;a = ta;nrm a;cross','a = ta;nrm a;b = qa;nrm b;cross2']
for o,a0,a1,a2 in itertools.product(OD,A0,A1,A2):
  t=''
  for st in o.split(';'):
    if '=' in st: l,r=st.split(' = '); t+='%s = %s; '%({'a':a0,'b':a1}[l],r)
    elif st.startswith('nrm'): t+='nrm(%s); '%{'a':a0,'b':a1}[st[4]]
    elif st=='cross': t+='%s.crs(%s, %s); '%(a2,a0,a1)
    else: t+='{ const W& u = %s; const W& v = %s; %s.crs(u, v); } '%(a0,a1,a2)
  X.append((t,(OD.index(o),a0,a1,a2)))
PO=['T.col(3)','T.c3']
for (x,nx),(b,c),(n,nn),(p,ps),(h,on) in itertools.product(X,enumerate(CP),enumerate(NN),enumerate(['a.c3 = xa; ','a.col(3) = xa; ']),enumerate([o0,o1])):
  if n and nx[0]: continue
  hh='static inline void s1(M3& T, const W& qa, const W& ta) { '+x+'}'
  J.append((s.replace(o0,on).replace('NN',nn).replace('S1',hh).replace('struct M3 { W a, b, c;','struct M3 { W a, b, c; inline void st(const M3& o) { a = o.a; col(1) = o.col(1); col(2) = o.col(2); }').replace('BODY','s1((M3&)a, qa, ta); '+ps+'s1((M3&)b, qb, tb); '+ps.replace('xa','xb').replace('a.c','b.c')+c),nx+(b,n,p,h)))
print(len(J)); ev(J,out='hp/kz2',top=5); raw(open(S+'/hp/kz2.cpp').read(),n=0,m=60)
