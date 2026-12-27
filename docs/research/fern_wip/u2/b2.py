exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
t=open(S+'/u2/a1.py').read(); exec(t[t.index("LE='"):t.index("# GetWave")])
t=open(S+'/u2/b1.py').read(); exec(t[t.index("H=DL+LE"):t.index("for sw in")])
O=[]
for sw in ('le','bs'):
 for bt in ('char*','u32','int'):
  for oo in ('OF + s->m_20','s->m_20 + OF'):
   for q in ('int o = SW(n->m_4); if (n->m_4 == 0) return g_012043a0_;','int o = SW(n->m_4); if (!n->m_4) return ""; ','int o = n->m_4 ? SW(n->m_4) : 0; if (n->m_4 == 0) return g_012043a0_;'):
    for d in ('case 0: n = stub_00a95398(id, a, 0); if (!n) return 0; break; case 2: n = fn_00a95188(id, a, b); if (!n) return 0; break; case 1: { int c; n = fn_00a952ac(id, a, &c); if (!n) return 0; for (int i = 0; i < c; i++) { if (n->m_24 <= b && n->m_25 >= b && n->m_4) return RR1; n = (Nm*)((char*)n + SW(n->m_8)); } return 0; } default: %s return 0;',
    'case 0: n = stub_00a95398(id, a, 0); if (!n) return 0; break; case 2: n = fn_00a95188(id, a, b); if (!n) return 0; break; case 1: { int c; n = fn_00a952ac(id, a, &c); if (!n) return 0; for (int i = 0; i < c; i++) { if (n->m_24 <= b && n->m_25 >= b) { int o = SW(n->m_4); if (n->m_4) return RR2; } n = (Nm*)((char*)n + SW(n->m_8)); } return 0; } default: %s return 0;'):
     cv='' if bt=='char*' else '(const char*)'
     r=lambda of:cv+'('+oo.replace('OF',of)+')'
     O.append((H.replace('char* m_20;','%s m_20;'%bt),('Rs* s = fn_00a93b0c(id, "ReqToName"); if (!s || !s->m_20) return 0; Nm* n; switch (k) { '+(d%e)+' } '+q+' return RR2;').replace('RR1',r('SW(n->m_4)')).replace('RR2',r('o')).replace('SW',sw)))
G('00a95480','int id, int k, int a, int b','iiii',O,'const char*',w=1500)
t=open(S+'/u2/b1.py').read(); i=t.index("O=[]\nfor ty in"); exec(t[i:t.index("G('00a89220'")])
sc,D=bat.score('00a89220',['#include "wkc2.h"\n'+h+'int f(int k, int n) { %s }\n// as ._Z1fii 00a89220\n'%b for h,b in O]); print(sc)
O=[(h,b.replace('fn_00bc80a0(g_01534ce0_.m_496, 0, 8192);',x).replace('m_484 = 1',y)) for h,b in O[:12] for x in ('fn_00bc80a0(g_01534ce0_.m_496, 0, 8192);','fn_00bc80a0(&g_01534ce0_.m_496, 0, sizeof(g_01534ce0_.m_496));') for y in ('m_484 = 1','m_484 = true')]
O+=[(h.replace('int m_484;','volatile int m_484;'),b) for h,b in O]+[(h.replace('int m_484;','u32 m_484;').replace('int m_8688','char* m_8688'),b) for h,b in O]
O+=[(h,b.replace('return 1;','return true;')) for h,b in O]
G('00a89220','int k, int n','ii',O,'int',w=300)
G('00a89220','int k, int n','ii',O,'bool',w=1200)
