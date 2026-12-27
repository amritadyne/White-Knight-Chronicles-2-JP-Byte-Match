from alt import *
import itertools
s=src('00aff8e4'); i=s.index('\nvoid f('); pre=s[:i]; V=[]
import random; random.seed(3)
c3=['p->m_16 = 0;','p->m_18 = 12;','p->m_12 = 20;','p->m_14 = 2;']; c7=['p->m_16 = 0;','p->m_18 = 12;','p->m_20 = 20;','p->m_12 = 36;','p->m_14 = 3;']
def B(a,b,c,hd,sg='Vb* p, int k, u32 n, u32 f',mg='P2Vbijj',sz='p->m_12 * p->m_8'):
    V.append(pre+'\nvoid f(%s) { %s switch (k) { case 1: %s break; case 3: %s break; case 7: %s break; } fn_00bc80a0(p->m_24, 0, %s); }\n// as ._Z1f%s 00aff8e4\n'%(sg,hd,a,b,c,sz,mg))
T='if (n > 8) __asm__ volatile ("tw 31,1,1"); '
H1=T+'p->m_0 = k; p->m_4 = f; p->m_8 = n; p->m_12 = 0; p->m_16 = 0; p->m_18 = 0; p->m_20 = 0;'
P3=list(itertools.permutations(c3)); P7=list(itertools.permutations(c7)); random.shuffle(P7)
for a in ('p->m_12 = 12; p->m_14 = 1;','p->m_14 = 1; p->m_12 = 12;'):
  for x in range(24): B(a,' '.join(P3[x]),' '.join(P7[x]),H1)
r=run('00aff8e4',V,900)
D=[]
import bat
r,_=bat.score('00aff8e4',V,fl=['-O2']); print(sorted(zip(r,range(len(r))))[:8])
