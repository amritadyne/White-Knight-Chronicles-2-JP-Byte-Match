import bat,os,itertools
S=os.environ['S']
s=open(S+'/tym/p20_00b5de60.cpp').read()
s=s.replace('void* n = d->m_20;','u32 n = d->m_20;')
K0='u16 k = a->k; if ((u16)(k - 13) <= 10) m |= 1 << (u16)(k - 13);'; assert K0 in s
CS=' '.join('case %d:'%i for i in range(13,24))
KS=['switch (a->k) { %s m |= 1 << (a->k - 13); break; }'%CS,'u16 k = a->k; switch (k) { %s m |= 1 << (k - 13); break; }'%CS,'u32 k = a->k; switch (k) { %s m |= 1 << (k - 13); break; }'%CS,'int k = a->k; switch (k) { %s m |= 1 << (k - 13); break; }'%CS]
E0='static inline char* el('
LS=['u32 o8 = l->m_8; Sg* s = (Sg*)el(t, o8);','char* o8 = (char*)t + l->m_8; Sg* s = (Sg*)(o8 + t->m_16);','Sg* s = (Sg*)((char*)t + l->m_8 + t->m_16);','Sg* s = (Sg*)(l->m_8 + (char*)t + t->m_16);','u32 b = t->m_16; Sg* s = (Sg*)((char*)t + l->m_8 + b);','Sg* s = (Sg*)el2(t, l->m_8);','Sg* s = (Sg*)el2(t, l->m_8); u32 mx = t->m_54;']
L0='u32 o8 = l->m_8; Sg* s = (Sg*)el(t, o8);'; assert L0 in s
s=s.replace(E0,'static inline char* el2(const Tm* t, u32 i) { u32 b = t->m_16; return (char*)t + i + b; }\n'+E0,1)
V=[]
for k in KS:
 for l in LS:
  for c in ('u32 c = l->m_4;',):
   for cf in ('i != c','i < c'):
    x=s.replace(K0,k).replace(L0,l).replace('i != c',cf)
    if 'mx' in l: x=x.replace('< t->m_54','< mx')
    V.append(x)
r,D=bat.score('00b5de60',V,fl=['-O2']); k=r.index(min(r)); print(r); bat.show('00b5de60',D[k],900) if r[k] else 0
open(S+('/keep/hj_00b5de60.cpp' if r[k] else '/gm/u2_00b5de60.cpp'),'w').write(V[k]); print(V[k][V[k].index('f(Tm*'):])
