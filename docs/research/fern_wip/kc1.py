from hv1 import *; import itertools
s=open(S+'/hp/kb9.cpp').read(); init('00fe5938',s)
i=s.index('V4 s0 ='); e=s.index('const float inv =')
M=['V4 s = vec_madd(vec_madd(r0, r0, ZERO()), a->m_48, ZERO()); s = vec_add(s, vec_madd(vec_madd(r1, r1, ZERO()), b->m_48, ZERO()));','V4 s0 = vec_madd(r0, r0, ZERO()); V4 s1 = vec_madd(r1, r1, ZERO()); s0 = vec_madd(s0, a->m_48, ZERO()); s1 = vec_madd(s1, b->m_48, ZERO()); const V4 s = vec_add(s0, s1);','V4 s0 = vec_madd(r0, r0, ZERO()); V4 s1 = vec_madd(r1, r1, ZERO()); s1 = vec_madd(s1, b->m_48, ZERO()); s0 = vec_madd(s0, a->m_48, ZERO()); const V4 s = vec_add(s0, s1);','V4 s0 = vec_madd(r0, r0, ZERO()); V4 s1 = vec_madd(r1, r1, ZERO()); const V4 ma = a->m_48, mb = b->m_48; s0 = vec_madd(s0, ma, ZERO()); s1 = vec_madd(s1, mb, ZERO()); const V4 s = vec_add(s0, s1);','V4 s0 = vec_madd(r0, r0, ZERO()); V4 s1 = vec_madd(r1, r1, ZERO()); const V4 mb = b->m_48, ma = a->m_48; s0 = vec_madd(s0, ma, ZERO()); s1 = vec_madd(s1, mb, ZERO()); const V4 s = vec_add(s0, s1);']
K=['((u8*)k)[3] = 13;','k->m_32[0] = x;','k->m_32[1] = y;','k->m_32[2] = f;']; k0=s.index(K[0]); k1=s.index(K[3])+len(K[3]); J=[]
for a,m in enumerate(M):
  for q in itertools.permutations(range(4)): J.append((s[:i]+m+' '+s[e:k0]+' '.join(K[j] for j in q)+s[k1:],(a,q)))
ev(J,out='hp/kc1',top=4); raw(open(S+'/hp/kc1.cpp').read(),n=0,m=60)
