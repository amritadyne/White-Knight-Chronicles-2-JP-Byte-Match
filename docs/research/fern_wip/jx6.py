from hv1 import *; import itertools
s=open(S+'/hp/jx5_1.cpp').read(); init('00f03e80',s); gmk.Y='_ZN1Q1fERK3hkVS2_S2_S2_f'
A='x = vec_nmsub(qa.q, bw, x);'; T='t2.f[0] = dt + dt;'; M='m_16 = qa;'; W='hkV& w = m_48;'
J=[(s,'0')]
As=[A,'x = vec_nmsub(vec_ld(0, &qa.q), bw, x);','const V4 a9 = vec_ld(0, &qa.q); x = vec_nmsub(a9, bw, x);']
Ms=[M,'m_16.q = vec_ld(0, &qa.q);','{ const hkV t = qa; m_16 = t; }','vec_st(vec_ld(0, &qa.q), 0, &m_16.q);','vec_st(qa.q, 0, &m_16.q);']
Ts=[T,'*(float*)&t2 = dt + dt;','((volatile UF&)t2).f[0] = dt + dt;']
Fs=[('const V4 a = vec_ld(0, &qa.q);',x) for x in ('const V4 a = vec_ld(0, &qa.q);','const V4 a = vec_ld(0, (const float*)&qa);','const V4 a = (V4)vec_ld(0, (const B4*)&qa);','const V4 a = vec_ld(0, &m_16.q);')]
Ws=[W,'hkV* wp = &m_32; hkV& w = *++wp;','hkV& w = (&v)[1];','struct Z { hkV h[4]; }; hkV& w = ((Z*)this)->h[3];']
for (a,x),(b,m),(c,t),(d,f),(e,w) in itertools.product(enumerate(As),enumerate(Ms),enumerate(Ts),enumerate(Fs),enumerate(Ws)):
  J.append((s.replace(A,x).replace(M,m).replace(T,t).replace(*f).replace(W,w),(a,b,c,d,e)))
ev(J,out='hp/jx6',top=5); raw(open(S+'/hp/jx6.cpp').read(),n=0,m=60)
