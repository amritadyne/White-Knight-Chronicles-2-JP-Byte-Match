import bat,os,itertools
S=os.environ['S']
s=open(S+'/tym/p20_00b5de60.cpp').read()
K0='u16 k = a->k; if ((u16)(k - 13) <= 10) m |= 1 << (u16)(k - 13);'
s=s.replace('u32 o8 = l->m_8; Sg* s = (Sg*)el(t, o8);','char* o8 = (char*)t + l->m_8; Sg* s = (Sg*)(o8 + t->m_16);')
KS=[]; H=[]
CS=' '.join('case %d:'%i for i in range(13,24))
for ty in ('u16','u32','int','s16'):
 for c in ('k >= 13 && k <= 23','(u16)(k - 13) <= 10','k < 24 && k > 12','(u16)(k - 13) < 11'):
  for sh in ('1 << (k - 13)','1u << (k - 13)','1 << (u16)k - 13'):
   H.append('static inline u32 bt(%s k) { if (%s) return %s; return 0; }\n'%(ty,c,sh)); KS.append('m |= bt(a->k);')
   H.append('static inline void bt(u32& m, %s k) { if (%s) m |= %s; }\n'%(ty,c,sh)); KS.append('bt(m, a->k);')
   H.append(''); KS.append('%s k = a->k; if (%s) m |= %s;'%(ty,c,sh))
   H.append(''); KS.append('const At& q = *a; if (%s) m |= %s;'%(c.replace('k','q.k'),sh.replace('k','q.k')))
 H.append('static inline u32 bt(%s k) { switch (k) { %s return 1 << (k - 13); } return 0; }\n'%(ty,CS)); KS.append('m |= bt(a->k);')
 H.append('enum Ek { E13 = 13, E23 = 23, Ex = 65535 }; static inline void bt(u32& m, Ek k) { switch (k) { %s m |= 1 << (k - 13); } }\n'%CS.replace('case ','case (Ek)')); KS.append('bt(m, (Ek)a->k);')
V=[]
for k,h in zip(KS,H):
 for n in ('u32','u16','int'):
  for an in ('d->m_22 * 16','(d->m_22 << 4)'):
   V.append(s.replace(K0,k).replace('static inline char* el(',h+'static inline char* el(',1).replace('void* n = d->m_20;',n+' n = d->m_20;').replace('d->m_22 * 16',an))
r,D=bat.score('00b5de60',V,fl=['-O2']); k=r.index(min(r)); print(sorted(r)[:8]); bat.show('00b5de60',D[k],900) if r[k] else 0
open(S+('/keep/hj_00b5de60.cpp' if r[k] else '/gm/u2_00b5de60.cpp'),'w').write(V[k]); print(V[k][V[k].index('static inline'):])
