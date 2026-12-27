from rf1 import *
import itertools
s=open(S+'/keep/qz_00b2e754.cpp').read(); V=[]
a='o->a = b->m_40; u32 w = b->m_32, v = b->m_44, t = b->m_48; o->b = w; o->d = v; o->c = v; o->e = t; b->m_52 = 1;'
assert a in s
s=s.replace('\nGm g_01550498_;\n','\nextern Gm g_01550498_;\n')
L={'w':'u32 w = b->m_32;','v':'u32 v = b->m_44;','t':'u32 t = b->m_48;','x':'u32 x = b->m_40;'}
for p in itertools.permutations('wvtx'):
  for st in ('o->a = x; o->b = w; o->d = v; o->c = v; o->e = t; b->m_52 = 1;','o->a = x; b->m_52 = 1; o->b = w; o->d = v; o->c = v; o->e = t;','b->m_52 = 1; o->a = x; o->b = w; o->d = v; o->c = v; o->e = t;','o->a = x; o->b = w; o->c = v; o->d = v; o->e = t; b->m_52 = 1;'):
    V.append(s.replace(a,' '.join(L[c] for c in p)+' '+st))
r,D=bat.score('00b2e754',V,fl=['-O3']); o=sorted(range(len(r)),key=lambda i:r[i])[:12]; print([r[i] for i in o])
W=[V[i].replace('\nextern Gm','\nGm') for i in o]; g3('00b2e754',W)
