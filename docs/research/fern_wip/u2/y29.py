exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
import itertools
T=open(S+'/u2/y26.py').read(); LS='struct Ls { Ls *n, *p; }; struct Hd { Ls l; int m_8; int m_12; };\n'
ns={}; exec('LS=%r\n'%LS+T[T.index("t=LS+"):T.index("for h in (t,")],ns); h=ns['t'].replace('extern Sg g_01538a80_;','')+'Sg g_01538a80_;\n'
O=[]
st=['g_01538a80_.m_12.l.n = &g_01538a80_.m_12.l;','g_01538a80_.m_12.l.p = &g_01538a80_.m_12.l;','g_01538a80_.m_28.l.n = &g_01538a80_.m_28.l;','g_01538a80_.m_28.l.p = &g_01538a80_.m_28.l;']
c1='g_01538a80_.m_12.m_8 = -1; g_01538a80_.m_12.m_12 = 0;';c2='g_01538a80_.m_28.m_8 = -1; g_01538a80_.m_28.m_12 = 0;'
A='fn_00bc80a0(&g_01538a80_, 0, 76); fn_00aa5bb0(cfg, "sgx-res-nslot", &g_01538a80_.m_8, 64); g_01538a80_.m_4 = (char*)fn_00aa6780(g_01538a80_.m_8 * 424, 1); if (!g_01538a80_.m_4) return 0; %s fn_00aa4abc(&g_01538a80_.m_28, g_01538a80_.m_4, g_01538a80_.m_8, 424); g_01538a80_.m_0 = 1; return 1;'
for p in itertools.permutations(range(4)):
  x=[st[i] for i in p]
  for z in (x+[c1,c2],x[:2]+[c1]+x[2:]+[c2],x[:2]+[c2]+x[2:]+[c1]): O.append((h,A%' '.join(z)))
for a,b in itertools.product(('n','p'),repeat=2):
  oa={'n':'p','p':'n'}
  ch=lambda k,f:'g_01538a80_.m_%d.l.%s = g_01538a80_.m_%d.l.%s = &g_01538a80_.m_%d.l;'%(k,f,k,oa[f],k)
  O.append((h,A%' '.join([ch(12,a),c1,ch(28,b),c2]))); O.append((h,A%' '.join([ch(28,b),c2,ch(12,a),c1])))
G('00a97090','u32 cfg','j',O,'int',w=700)
s=['#include "wkc2.h"\n'+hh+'int f(u32 cfg) { %s }\n// as ._Z1fj 00a97090\n'%b for hh,b in O]
sc,D=bat.score('00a97090',s); print(sc)
b=O[sc.index(min(sc))]
V=[]
V.append((b[0].replace('fn_00aa5bb0(u32','fn_00aa5bb0(const void*'),b[1])) ; V.append((b[0],b[1].replace('fn_00aa5bb0(cfg, "sgx-res-nslot", &g_01538a80_.m_8, 64);','int* q = &g_01538a80_.m_8; fn_00aa5bb0(cfg, "sgx-res-nslot", q, 64);')))
V.append((b[0].replace('int m_8; Hd','int m_8[1]; Hd'),b[1].replace('&g_01538a80_.m_8','g_01538a80_.m_8').replace('m_8 * 424','m_8[0] * 424').replace('m_4, g_01538a80_.m_8,','m_4, g_01538a80_.m_8[0],')))
G('00a97090','const void* cfg','PKv',[V[0]],'int')
G('00a97090','u32 cfg','j',V[1:],'int')
