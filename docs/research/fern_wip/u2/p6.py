import os,re,itertools
S=os.environ['S']
exec(open(S+'/u2/i.py').read().split('# record writers')[0])
O=[];K=[]
for lt in ('void*','struct Nd*','struct Sn*','u32'):
 for vt in ('void*','Nd*','Sn*'):
  D='struct Nd { LT m_0; LT m_4; int m_8; }; struct Sn { LT m_0; LT m_4; int m_8; int m_12; }; struct G1 { int a, b, c; Nd m_12; }; extern G1 g_01538a80_;\n#define P(x) ((Nd*)(x))\nstatic inline LT nx(Nd* s) { return s->m_4; } static inline int id(Nd* s) { return s->m_8; }\n'.replace('LT',lt)
  B=['int n = 0; V s = (V)g_01538a80_.m_12.m_4; while (P(s)->m_8 >= 0) { STORE s = (V)P(s)->m_4; } return n;',
  'int n = 0; V s = (V)&g_01538a80_.m_12; while (P(P(s)->m_4)->m_8 >= 0) { s = (V)P(s)->m_4; STORE } return n;',
  'int n = 0; if (P(g_01538a80_.m_12.m_4)->m_8 >= 0) { V s = (V)g_01538a80_.m_12.m_4; for (;;) { STORE int v = P(P(s)->m_4)->m_8; s = (V)P(s)->m_4; if (v < 0) break; } } return n;',
  'int n = 0; for (V s = (V)nx(&g_01538a80_.m_12); id(P(s)) >= 0; s = (V)nx(P(s))) { STORE } return n;']
  for bi,b in enumerate(B):
    for st in ('*o++ = (Sn*)s; n++;','o[n] = (Sn*)s; n++;','if (o) o[n] = (Sn*)s; n++;'):
        O.append(D+'int f(Sn** o) { %s }\n// as ._Z1fPP2Sn 00a93740\n'%b.replace('STORE',st).replace('(V)','(%s)'%vt).replace('V s','%s s'%vt)); K.append((lt,vt,bi,st[:6]))
r=[]
for i in range(0,len(O),48): r+=bat.score('00a93740',O[i:i+48])[0]
for x,k in sorted(zip(r,K))[:14]: print(x,k)
go('00a93740',[O[r.index(min(r))]])
