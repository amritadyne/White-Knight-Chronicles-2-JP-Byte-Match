import re
src=open(S+'/ii5.py').read() if 0 else None
import os,sys; S=os.environ['S']; sys.argv=['x','ii2']
import io; _o=sys.stdout; sys.stdout=io.StringIO()
exec(open(S+'/ii5.py').read().split("s=cds('00d191a0'")[0]); sys.stdout=_o
import gmk
init('00d191a0',b); T=gmk.TG
def parts(O):
  if not O: return None
  return (cnt(T[24:60],O[24:60]), sum(1 for x,y in zip([l for l in T if l.startswith('add r27')],[l for l in O if re.match(r'add r27,',l)]) if x!=y), T[180:192]==O[180:192], len(O)-len(T))
J=[(b,'0')]
for o,A,n in ((s1,S1,'s1'),(s2,S2,'s2'),(s3,S3,'s3'),(s4,S4,'s4'),(fe,FE,'fe')): J+=[(b.replace(o,x),(n,k)) for k,x in enumerate(A)]
pn=lambda k:''.join('extern int zz%d;\n'%i for i in range(k))
J+=[(b.replace('struct RO',pn(k)+'struct RO',1) if 'struct RO' in b else pn(k)+b,('pad',k)) for k in range(1,400,9)]
AI='static inline __attribute__((always_inline)) '
J+=[(b.replace(AI,'static inline ') ,'noai'),(b.replace('c(p, g_cls)','c(p, &g_cls[0])'),'cls')]
from collections import defaultdict; D=defaultdict(list)
def f(j):
  try: O=O_(j[0]); return parts(O),cnt(T,O) if O else 0,j[1]
  except Exception as e: return None,0,j[1]
with ThreadPoolExecutor(4) as p:
  for a,c,n in p.map(f,J): D[(str(a),c)].append(n)
for k,v in sorted(D.items(),key=lambda x:x[0][1]): print(k,len(v),v[:4])
