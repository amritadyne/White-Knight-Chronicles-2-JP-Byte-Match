import bat,os,itertools
S=os.environ['S']; b=open(S+'/keep/hj_00b5dd18.cpp').read(); print(b[b.index('static inline void bt') if 'static inline void bt' in b else b.index('static inline u32 bt'):][:300]); print(b[b.index('u32 f('):])
V=[]
import re
fr=re.search(r'for \(u32 j[^)]*\)',b)[0]
for n in ('u32 n','int n','u16 n','const u32 n','s64 n'):
 for jt in ('u32','int','u16'):
  for c in ('j < n','j != n','j < d->m_20'):
   for uf in ('','if (n) '):
    x=b.replace('u16 n =',n+' ='); x=x.replace(fr,uf+fr.replace('u32 j',jt+' j').replace('j < n',c).replace('j != 0',c if 0 else 'j != 0')); V.append(x)
r,D=bat.score('00b5dd18',V,fl=['-O2']); k=r.index(min(r)); print(sorted(r)[:5],k); bat.show('00b5dd18',D[k],700) if r[k] else 0
open(S+('/keep/hj_00b5dd18.cpp' if r[k] else '/gm/u2_00b5dd18.cpp'),'w').write(V[k])
