from mab import *
import mh1, re
O={k:list(v) for k,v in F.items()}; F.clear()
PL={'00b02fd8':'short c, d; int e; void* p;','00b02c68':'u32 v; int d[2]; %s v4;','00b02ba4':'u32 v; int e; int d; %s v4;','00b027c4':'short c, d; int e; int z; V4 v4;','00b03420':'short c, d; int e; int z; V4 v4;','00b02a2c':'short c, d; int e; int g; int h;'}
for a,L in O.items():
  out=[]
  for k,s in L:
    vt=re.search(r'struct Pk : Hd \{([^}]*)\}',s).group(1)
    pl=PL[a]
    if '%s' in pl: pl=pl%('Vf' if 'Vf v' in vt else 'V')
    s=re.sub(r'struct Pk : Hd \{[^}]*\}','struct Pk { short a, b; union { struct { %s } s; int all[7]; } u; }'%pl,s)
    s=s.replace('p->u.s.','p->@').replace('p->u.v','p->@v')
    s=re.sub(r'p->v\b','p->@v4',s); s=re.sub(r'p->([epgh])\b',r'p->@\1',s)
    out.append((k,s.replace('p->@','p->u.s.')))
  F[a]=out
from mam import main
if __name__=='__main__': main()
