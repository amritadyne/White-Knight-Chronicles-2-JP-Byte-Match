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

b2=cl(b,2).replace(s2,S2[3]); 
def V():
  yield b2,'0'
  h=re.search(r'void fr_\([^\n]*',b2).group(0); f2='fr_(e.p, e.m)'; assert f2 in b2
  c0='Ca c(p, &g_cls);'; assert c0 in b2,b2[b2.index('fr_('):][:200]
  for nm,ty,ar,us in (('ref','const hkClass& k','g_cls','&k'),('ptr','const hkClass* k','&g_cls','k'),('cptr','const hkClass* const k','&g_cls','k'),('v','const void* const k','&g_cls','k')):
    yield b2.replace('void fr_(void* const p, ','void fr_(void* const p, %s, '%ty).replace('void fr_(void* p, ','void fr_(void* p, %s, '%ty).replace(c0,'Ca c(p, %s);'%us).replace(f2,'fr_(e.p, %s, e.m)'%ar),('par',nm)
  for nm,d in (('loc','const hkClass* const k = &g_cls; Ca c(p, k);'),('lref','const hkClass& k = g_cls; Ca c(p, &k);'),('lv','const void* k = &g_cls; Ca c(p, k);'),('lu','const unsigned long k = (unsigned long)&g_cls; Ca c(p, (const void*)k);'),('lcc','const char* k = (const char*)&g_cls; Ca c(p, k);'),('sz','Ca c(p, (const char*)&g_cls + 0);')): yield b2.replace(c0,d),nm
  CA=re.search(r'Ca\(const void\* p, const void\* c\) __asm__\("fn_00cd88c0"\);',b2).group(0)
  for nm,d,u in (('cref','Ca(const void* p, const hkClass& c) __asm__("fn_00cd88c0");','g_cls'),('cwr','struct Raw {}; Ca(const void* p, const hkClass* c) __asm__("fn_00cd88c0");','&g_cls'),('cu','Ca(const void* p, unsigned long c) __asm__("fn_00cd88c0");','(unsigned long)&g_cls'),('cval','Ca(void* p, const void* c) __asm__("fn_00cd88c0");','&g_cls')): yield b2.replace(CA,d).replace(c0,'Ca c(p, %s);'%u).replace('struct Ca {','struct hkClass; struct Ca {'),nm
  yield b2.replace('W::~W() { Ar<El>& a = m_0;','W::~W() { Ar<El>& a = m_0; const hkClass* const k = &g_cls;').replace(f2,'fr_(e.p, e.m)'),'out'
  for x,n in list(J0): yield x,n
J0=[(cl(b,2).replace(s2,S2[3]).replace(fr_l,y),('sty',i)) for fr_l,L in ((s1,S1),(fe,FE),(s3,S3),(s4,S4)) for i,y in enumerate(L)]
J=list(V())
from collections import defaultdict; D=defaultdict(list)
def f(j):
  try: O=O_(j[0]); return parts(O),cnt(T,O) if O else 0,j[1]
  except Exception as e: return None,0,j[1]
with ThreadPoolExecutor(4) as p:
  for a,c,n in p.map(f,J): D[(str(a),c)].append(n)
for k,v in sorted(D.items(),key=lambda x:x[0][1]): print(k,len(v),v[:4])
