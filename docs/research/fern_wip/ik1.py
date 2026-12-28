from ij1 import *; import itertools
b=open(S+'/hp/ij5.cpp').read(); init('00dc2200',b)
rs='void rs(int n, int s) __asm__("fn_00c86700");'; assert rs in b
RS=[rs,'static void rs_(void* a, int n, int s) __asm__("fn_00c86700"); void rs(int n, int s) { rs_(this, n, s); }','static void rs_(unsigned long a, int n, int s) __asm__("fn_00c86700"); void rs(int n, int s) { rs_((unsigned long)this, n, s); }','int rs(int n, int s) __asm__("fn_00c86700");','void rs(long n, int s) __asm__("fn_00c86700");']
SG='const Cd& a, const Cd& b, const In& in, Mg* g'
SGs=[SG,'const Cd& a, const Cd& b, const In& in, unsigned long g_',SG.replace('Mg* g','void* g_'),SG.replace('const In& in','const In* const ip_'),SG.replace('const Cd& a','const Cd* const ap_'),SG.replace('const Cd& b','const Cd* const bp_'),SG.replace('Mg* g','Mg& g_')]
pre={1:'Mg* const g = (Mg*)g_;',2:'Mg* const g = (Mg*)g_;',3:'const In& in = *ip_;',4:'const Cd& a = *ap_;',5:'const Cd& b = *bp_;',6:'Mg* const g = &g_;',0:''}
ini={1:'(Mg*)g_',2:'(Mg*)g_',6:'&g_'}
VT=[('','' )]
J=[]
for i,r in enumerate(RS):
  for j,s in enumerate(SGs):
    y=b.replace(rs,r).replace('M(%s);'%SG,'M(%s);'%s).replace('M::M(%s) : CA(g) {'%SG,'M::M(%s) : CA(%s) { %s'%(s,ini.get(j,'g'),pre[j]))
    y=re.sub(r'// as \.\S+','// as .'+{0:'_ZN1MC1ERK2CdS2_RK2InP2Mg',1:'_ZN1MC1ERK2CdS2_RK2Inm',2:'_ZN1MC1ERK2CdS2_RK2InPv',3:'_ZN1MC1ERK2CdS2_PK2InP2Mg',4:'_ZN1MC1EPK2CdRS1_RK2InP2Mg',5:'_ZN1MC1ERK2CdPS1_RK2InP2Mg',6:'_ZN1MC1ERK2CdS2_RK2InR2Mg'}[j],y); J.append((y,(i,j)))
import gmk
def f(j):
  try:
    m=re.search(r'// as \.(\S+)',j[0])[1]; O=comp(m,j[0],gmk.FL); return cnt(gmk.TG,O),j[1]
  except Exception as e: return 9999,j[1]
with ThreadPoolExecutor(4) as p: R=sorted(p.map(f,J))
print(R)
