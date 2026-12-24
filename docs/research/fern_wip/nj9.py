import sys,os,itertools,re
import nj7; from nj7 import *
from mam import main
F.clear()
dd={k:v[0] for k,v in O2.items()}; dd['mc']=O2['mc'][1]; dd['es']=O2['es'][1]; z=build(dd)
a='if (n <= 1) return 0; u32 t = 0; u32 k = bp(fmt); for'; assert a in z
P=[]
for r in ('u32 k = bp(fmt); if (n <= 1) return 0; u32 t = 0; for','u32 t = 0; u32 k = bp(fmt); if (n <= 1) return t; for','u32 t = 0; u32 k = bp(fmt); if (n > 1) for','u32 k = bp(fmt); if (n < 2) return 0; u32 t = 0; for','u32 t = 0; u32 k = bp(fmt); for','u32 k = bp(fmt); u32 t = 0; if (!(n > 1)) return 0; for'):
  for lp in ('for (u32 i = 1; i < n; i++)','for (int i = 1; i < n; i++)','u32 i = 1; do','for (u32 i = n - 1; i > 0; i--)','for (u32 i = 1; i != n; i++)','for (u8 i = 1; i < n; i++)'):
    t=z.replace(a,r).replace('for (u32 i = 1; i < n; i++)',lp)
    if 'do' in lp:
      if 'if (n > 1) for' in r: continue
      t=t.replace('(w * h); } } return t;','(w * h); } } while (++i < n); return t;')
      t=t.replace('for u32 i = 1; do','u32 i = 1; do')
    P.append(t)
P=[p.replace('for u32 i','u32 i').replace('for for','for') for p in P]
C('00b76f0c','jjhhb',*P)
if __name__=='__main__': main()
