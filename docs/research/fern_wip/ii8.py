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

S2=[x.replace('e.m.','m_.').replace('= e.m;','= m_;') for x in S2]
D0='extern const char g_cls[] __asm__("lbl_01557468");'; assert D0 in b
CL=[(D0,'g_cls'),(D0,'&g_cls[0]'),('struct hkClass; extern const hkClass g_cls __asm__("lbl_01557468");','&g_cls'),('struct Kl { int a[12]; }; extern const Kl g_cls __asm__("lbl_01557468");','&g_cls'),('struct Kl { int a[12]; }; extern Kl g_cls __asm__("lbl_01557468");','&g_cls'),('struct Kl { int a[12]; ~Kl(); }; extern const Kl g_cls __asm__("lbl_01557468");','&g_cls'),('extern char g_cls[] __asm__("lbl_01557468");','g_cls'),('extern int g_cls __asm__("lbl_01557468");','&g_cls'),('struct Kl { int a[12]; }; extern const Kl g_cls __asm__("lbl_01557468"); static inline const Kl& kr() { return g_cls; }','&kr()'),('extern const char g_cls[] __asm__("lbl_01557468"); static inline const void* kr() { return g_cls; }','kr()')]
def cl(x,k): return x.replace(D0,CL[k][0]).replace('c(p, g_cls)','c(p, %s)'%CL[k][1])
J=[(cl(b,k).replace(s2,x),('cl',k,i)) for k in range(len(CL)) for i,x in enumerate([s2]+(S2 if k in (0,2) else []))]
from collections import defaultdict; D=defaultdict(list)
def f(j):
  try: O=O_(j[0]); return parts(O),cnt(T,O) if O else 0,j[1]
  except Exception as e: return None,0,j[1]
with ThreadPoolExecutor(4) as p:
  for a,c,n in p.map(f,J): D[(str(a),c)].append(n)
for k,v in sorted(D.items(),key=lambda x:x[0][1]): print(k,len(v),v[:4])
