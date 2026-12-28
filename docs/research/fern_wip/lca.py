"""lca.py SECS I/N [MAXRAW] [KS]: label-shift scan over best.txt near misses; gains to $S/lca_ADDR.cpp and $S/lca.log"""
import sys,os,re,time; from lcp import pad; import gmk; from gmk import *; import gmk
S=os.environ['S']; E=time.time()+int(sys.argv[1]); I,N=map(int,sys.argv[2].split('/')); mx=int(sys.argv[3]) if len(sys.argv)>3 else 400
done=set(l.split()[0] for l in open(S+'/lca.done')) if os.path.exists(S+'/lca.done') else set()
L=[l.split() for l in open(S+'/best.txt')]; q=set(l.split()[0] for l in open(S+'/qsyms.txt')); m=set(open(S+'/m_now.txt').read().split())
L=[x for x in L if x[0] not in done and x[0] not in q and x[0] not in m and int(x[1])<=mx and int(x[0],16)%997%N==I]
print(len(L),'to do')
for x in L:
  if time.time()>E: break
  a=x[0]; f=[p for p in (S+'/best/%s.cpp'%a,S+'/'+x[2]) if os.path.exists(p)]
  with open(S+'/lca.done','a') as h: h.write(a+'\n')
  if not f: continue
  b=open(f[0]).read(); b=b if 'wkc2.h' in b else '#include "wkc2.h"\n'+b
  gmk.FL[:]=x[3:]
  if 'ppu_intrinsics' not in b: b=b.replace('#include "wkc2.h"','#include <altivec.h>\n#include <ppu_intrinsics.h>\n#include "wkc2.h"',1)
  try:
    init(a,b); T=gmk.TG; r=[]
    for k in (0,1,2,3,5,7,9,10,12,14,18,23,29,35,41):
      O=O_(pad(b,k)); r.append((cnt(T,O) if O else 9999,k))
      if k==9 and len(set(v for v,_ in r))==1: break
    lo=min(r)
    if lo[0]<r[0][0]:
      open(S+'/lca_%s.cpp'%a,'w').write(pad(b,lo[1])); s='%s %d -> %d k=%d'%(a,r[0][0],lo[0],lo[1]); print(s,flush=True); open(S+'/lca.log','a').write(s+'\n')
  except Exception as e: print(a,'err',str(e)[:60])
