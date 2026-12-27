exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
JQ='typedef long long s64; union Du { u64 u; struct { u32 a, b; } s; }; struct Jq { char h[48]; Du fl[2122]; int m_17024; int y; s64 cmd[258]; int m_19096, m_19100; char x[1120]; int m_20224, m_20228; } __attribute__((aligned(128)));\n'
H=JQ+'extern char g_012ffb80_[]; extern char g_00002508_[];\n'+stub('void','stub_00a90180','void*')
O=[]
H0=H
for nt in ('u16','u32'):
 for x in ('int','u64','s64'):
  H=H0+stub('void','stub_00a91cf0','void*, int, %s, int, int, int, int, int, %s'%(nt,x))
  for l in ('((u32)g_00002508_ + 15) >> 4','(u16)(((u32)g_00002508_ + 15) >> 4)','((u64)g_00002508_ + 15) / 16'):
   O.append((H,'stub_00a91cf0(q, (int)g_012ffb80_, %s, 0, 0, 0, 0, d, a); q->fl[q->m_17024 * 16 + 88].u = b; q->fl[q->m_17024 * 16 + 89].u = c; stub_00a90180(q);'%l))
import bat
for sg,m in (('int a, int b, int c, int d','iiii'),('u64 a, int b, int c, int d','yiii')):
 v=['#include "wkc2.h"\n'+h+'void f(Jq* q, %s) { %s }\n// as ._Z1fP2Jq%s 00a921c4\n'%(sg,b,m) for h,b in O]
 sc,D=bat.score('00a921c4',v); print(sc); i=sc.index(min(sc)); bat.show('00a921c4',D[i],400) if sc[i] else open(S+'/gm/u2_00a921c4.cpp','w').write(v[i])
s=open(S+'/keep/hj_00a90388.cpp').read(); H=s[s.index('\n')+1:s.index('typedef unsigned')]; B=s[s.index('void f('):]
v=[]
for el,ac in (('union Ue { int v; char c[4]; };','.v'),('struct Ue { int v; };','.v'),('union Ue { int v; u16 h[2]; };','.v')):
 for idx in ('g_01537780_.m_292 + 44','44 + g_01537780_.m_292'):
  for al in ('','__attribute__((aligned(16)))','__attribute__((aligned(8)))'):
   for de in ('extern ',''):
    v.append('#include "wkc2.h"\n'+H+el+' struct Aq2 { char z[40]; Ue m_40[10]; short* m_80; int m_84; char q[192]; int m_280, m_284, m_288, m_292; char zz[4000]; } '+al+'; '+de+'Aq2 g_01537780_;\n'+B.replace('.m_216[g_01537780_.m_292]++','.m_40[%s]%s++'%(idx,ac)))
sc,D=bat.score('00a90388',v); print(sc); i=sc.index(min(sc)); bat.show('00a90388',D[i],400) if sc[i] else open(S+'/gm/u2_00a90388.cpp','w').write(v[i])
