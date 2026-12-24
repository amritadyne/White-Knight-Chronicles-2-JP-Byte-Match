import sys,os
import nc1; from nc1 import *
B={k:[body(s) for l,s in v] for k,v in F.items()}
F.clear()
from mam import main
for k,q in (('00b8ae2c','P2CxPKhj'),('00b8a748','P2CxPKhj'),('00b8a930','P2CxPh')):
  P=[]
  for s in B[k]:
    if 'static inline void cp' not in s: continue
    for o in 'po': s=s.replace('if (!c) return 0x80f00001; if (!%s) return 0x80f00001;'%o,'if (!c || !%s) return 0x80f00001;'%o)
    P.append(s)
  C(k,q,*dict.fromkeys(P))
if __name__=='__main__': main()
