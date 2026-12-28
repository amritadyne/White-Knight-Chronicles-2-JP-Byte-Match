# swp.py ADDR SYM FLAGS SECS FILE... : sweep the number of unused declarations before the last function; best kept in $S/swp_ADDR.cpp
import os,sys,time,re,random
from swd import *
import bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; a,sy,fl,secs=sys.argv[1],sys.argv[2],sys.argv[3].split(),float(sys.argv[4]); F=sys.argv[5:]; T0=time.time(); T=bat.target(a)
src={f:open(f).read() for f in F}
J=[(n,f) for n in [int(x) for x in os.environ.get('NS',','.join(map(str,range(1,60)))).split(',')] for f in F]
def one(i):
  if time.time()-T0>secs: return None
  n,f=J[i]; s=src[f]; k=s.rindex('\n',0,s.rstrip().rindex('\n')+1) if not os.environ.get('TOP') else s.index('\n',s.rindex('#include'))
  d='\n'+' '.join('extern int zq%d;'%q for q in range(n)); s=s[:k]+d+s[k:]
  try: r=compf(sy,5000+i,s,fl)
  except Exception: return None
  return (bat.sc(T,r[1]) if r!='x' and r else 9999,n,f,s)
R=[r for r in ThreadPool(int(os.environ.get('NT','3'))).imap_unordered(one,range(len(J))) if r]
R.sort(key=lambda r:r[:3]); print(len(R),[(r[0],r[1],r[2][-9:]) for r in R[:8]])
for f in F: print(f[-9:],sorted({r[0] for r in R if r[2]==f})[:12])
open(S+'/swp_%s.cpp'%a,'w').write(R[0][3])
