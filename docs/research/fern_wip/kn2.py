from hv1 import *; import itertools
s=open(S+'/hp/jx5_1.cpp').read(); init('00f03e80',s); J=[]
print(open(S+'/hp/jx5_1.cpp').read().count('vec_ld'))
i=s.index('const V4 a = vec_ld'); e=s.index('hkV& w = m_48'); M=s[i:e]
A3=['a','qa.q','vec_ld(0, &qa.q)','m_16.q','(*(const hkV*)&qa).q','qa_.q']
B3=['b','qb.q','vec_ld(0, &qb.q)']
Adef=['const V4 a = vec_ld(0, &qa.q);','const V4 a = qa.q;','V4 a = qa.q;','const V4 a = m_16.q;']
Bdef=['const V4 b = vec_ld(0, &qb.q);','const V4 b = qb.q;']
for (p,ad),(q,bd),(u,x),(v,y),(w,d0),(z,sw) in itertools.product(enumerate(Adef),enumerate(Bdef),enumerate(A3),enumerate(B3),enumerate(['a','qa.q']),enumerate(['a','qa.q'])):
  t=M.replace('const V4 a = vec_ld(0, &qa.q);',ad).replace('const V4 b = vec_ld(0, &qb.q);',bd).replace('vec_nmsub(qa.q, bw, x)','vec_nmsub(%s, bw, x)'%x).replace('vec_madd(qb.q, aw, x)','vec_madd(%s, aw, x)'%y).replace('vec_madd(b, a, ZERO())','vec_madd(b, %s, ZERO())'%d0).replace('vec_splat(a, 3)','vec_splat(%s, 3)'%sw)
  J.append(((s[:i]+t+s[e:]).replace('hkV r;','hkV r; const hkV& qa_ = qa;',1),(p,q,u,v,w,z)))
print(len(J)); ev(J,out='hp/kn2',top=6); raw(open(S+'/hp/kn2.cpp').read(),n=0,m=50)
