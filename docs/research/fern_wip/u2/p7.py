import os,re,itertools
S=os.environ['S']
exec(open(S+'/u2/i.py').read().split('# record writers')[0])
O=[];K=[]
D='struct Nd { Nd* m_0; Nd* m_4; int m_8; }; struct Sn : Nd { int m_12; }; struct G1 { int a, b, c; Nd m_12; }; extern G1 g_01538a80_;\n'
N=['static inline Sn* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (Sn*)n; }\n','static inline Sn* nxt(Nd* s) { Nd* n = s->m_4; Sn* r = 0; if (n->m_8 >= 0) r = (Sn*)n; return r; }\n','static inline Sn* nxt(Nd* s) { Nd* n = s->m_4; return n->m_8 >= 0 ? (Sn*)n : 0; }\n','static inline bool nx2(Sn*& s) { Nd* n = s->m_4; if (n->m_8 < 0) return false; s = (Sn*)n; return true; }\n','static inline Nd* nxt(Nd* s) { return s->m_4->m_8 >= 0 ? s->m_4 : 0; }\n']
for i,n in enumerate(N):
  for l in ('for (Sn* s = nxt(&g_01538a80_.m_12); s; s = nxt(s)) { STORE }','Sn* s = nxt(&g_01538a80_.m_12); while (s) { STORE s = nxt(s); }','Sn* s = nxt(&g_01538a80_.m_12); if (s) do { STORE s = nxt(s); } while (s);'):
    if i==3: l='Sn* s = (Sn*)&g_01538a80_.m_12; while (nx2(s)) { STORE }'
    if i==4: l=l.replace('nxt(','(Sn*)nxt(')
    for st in ('*o++ = s; n++;','o[n] = s; n++;','if (o) o[n] = s; n++;','o[n++] = s;'):
        O.append(D+n+'int f(Sn** o) { int n = 0; %s return n; }\n// as ._Z1fPP2Sn 00a93740\n'%l.replace('STORE',st))
go('00a93740',O); r=bat.score('00a93740',O)[0]; print(r); go('00a93740',[O[1]])
