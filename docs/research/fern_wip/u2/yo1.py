from alt import *
import bat,itertools
s=src('00aff8e4'); i=s.index('\nvoid f('); pre=s[:i]; V=[]
C1=['p->m_12 = 12; p->m_14 = 1;','p->m_14 = 1; p->m_12 = 12;','p->m_12 = 12; p->m_14 = k;']
T='if (n > 8) __asm__ volatile ("tw 31,1,1"); '
S0=['p->m_0 = k; p->m_4 = f; p->m_8 = n; p->m_12 = 0; p->m_16 = 0; p->m_18 = 0; p->m_20 = 0;','p->m_0 = k; p->m_4 = f; p->m_8 = n; p->m_12 = p->m_16 = p->m_18 = p->m_20 = 0;','p->m_20 = 0; p->m_18 = 0; p->m_16 = 0; p->m_12 = 0; p->m_8 = n; p->m_0 = k; p->m_4 = f;','p->m_12 = 0; p->m_16 = 0; p->m_18 = 0; p->m_20 = 0; p->m_8 = n; p->m_0 = k; p->m_4 = f;']
S1='switch (%s) { case 1: %s break; case 3: p->m_16 = 0; p->m_18 = 12; p->m_12 = 20; p->m_14 = 2; break; case 7: p->m_16 = 0; p->m_18 = 12; p->m_20 = 20; p->m_12 = 36; p->m_14 = 3; break; }'
S2='switch (%s) { case 1: %s break; case 3: p->m_12 = 20; p->m_14 = 2; p->m_16 = 0; p->m_18 = 12; break; case 7: p->m_12 = 36; p->m_14 = 3; p->m_16 = 0; p->m_18 = 12; p->m_20 = 20; break; }'
M=' fn_00bc80a0(p->m_24, 0, p->m_12 * p->m_8); '
for s0 in S0:
 for sw in (S1,S2):
  for c in C1[::2]:
   for kk in ('k','p->m_0'):
    b=T+s0+' '+sw%(kk,c)+M
    V.append(pre+'\nvoid f(Vb* p, int k, u32 n, u32 f) { %s }\n// as ._Z1fP2Vbijj 00aff8e4\n'%b)
    V.append(pre+'\nstatic inline void in(Vb* p, int k, u32 n, u32 f) { %s }\nvoid f(Vb* p, int k, u32 n, u32 f) { in(p, k, n, f); }\n// as ._Z1fP2Vbijj 00aff8e4\n'%b)
    V.append(pre+'\nstatic inline void fm(Vb* p, int k) { %s }\nvoid f(Vb* p, int k, u32 n, u32 f) { %s %s fm(p, k); %s }\n// as ._Z1fP2Vbijj 00aff8e4\n'%(sw%(kk,c),T,s0,M))
    V.append((pre+'\nvoid f(Vb* p, u32 k, u32 n, u32 f) { %s }\n// as ._Z1fP2Vbjjj 00aff8e4\n'%b).replace('int m_0','u32 m_0'))
r,D=bat.score('00aff8e4',V,fl=['-O2']); o=sorted(zip(r,range(len(r)))); print(o[:12])
open(S+'/keep/hz_00aff8e4.cpp','w').write(V[o[0][1]]); bat.show('00aff8e4',D[o[0][1]],700)
