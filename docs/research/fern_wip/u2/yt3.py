from alt import *
import itertools
s=open(S+'/keep/hj_00abf810.cpp').read(); k='q->a = g_0141c5d8_.m_8; q->m_4 = 0x10630102; q->m_8 = q->m_12; q->m_28 = q->m_12; q->m_32 = 4; q->m_36 = 0;'
l='q->m_4 = 0; q->m_0 = 0;'; print(k in s, s.count(l))
V=[]
for x in ('q->m_0 = q->m_4 = 0;','q->m_0 = 0; q->m_4 = 0;','q->m_4 = q->m_0 = 0;'): V.append(s.replace(l,x))
V+=[v.replace('u8 m_4; char z[295]',c+' m_4; char z[295]') for v in [s]+V for c in ('bool','s8','char')]
r,D=bat.score('00abf810',V,fl=['-O2']); print(r); s=V[r.index(min(r))]
W=[]
P=[x.strip()+';' for x in k.split(';')[1:-1]]
for p in itertools.permutations(P): W.append(s.replace(k,'q->a = g_0141c5d8_.m_8; '+' '.join(p)))
run('00abf810',W,400)
