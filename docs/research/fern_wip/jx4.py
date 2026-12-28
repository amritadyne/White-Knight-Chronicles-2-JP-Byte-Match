from hv1 import *
s=open(S+'/hp/jx3_1.cpp').read(); init('00f03e80',s); gmk.Y='_ZN1Q1fERK3hkVS2_S2_S2_f'
A='x = vec_nmsub(qa.q, bw, x);'; B='x = vec_madd(qb.q, aw, x);'; C='hkV& w = m_48;'; assert A in s and B in s and C in s
J=[(s,'0')]
R1={'u':('(V4)*(const U4*)&qa','(V4)*(const U4*)&qb'),'b':('(V4)*(const B4*)&qa','(V4)*(const B4*)&qb'),'v':('*(const V4*)(const void*)&qa','*(const V4*)(const void*)&qb'),'l':('vec_ld(0, &qa.q)','vec_ld(0, &qb.q)'),'r':('m_16.q','qb.q')}
Cs=[C,'Q* const me = this; hkV& w = me->m_48;','hkV& w = (&m_0)[3];','hkV& w = ((hkV*)this)[3];','char* const cc = (char*)this; hkV& w = *(hkV*)(cc + 48);']
for k,(a,b) in R1.items():
  for ci,c in enumerate(Cs):
    t=s.replace(C,c); J.append((t.replace(A,A.replace('qa.q',a)).replace(B,B.replace('qb.q',b)),(k,ci)))
    J.append((t.replace('const V4 a = qa.q;','const V4 a = %s;'%a).replace('const V4 b = qb.q;','const V4 b = %s;'%b),(k,ci,'first')))
ev(J,out='hp/jx4',top=8); raw(open(S+'/hp/jx4.cpp').read(),n=0,m=60)
