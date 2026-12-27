import os,re,itertools
S=os.environ['S']
exec(open(S+'/u2/i.py').read().split('# record writers')[0])
O=[]
D='struct Sn { Sn* m_0; Sn* m_4; int m_8; }; struct G1 { int a, b, c; Sn m_12; }; extern G1 g_01538a80_;\n'
IN=['static inline Sn* nxt(Sn* s) { if (s->m_4->m_8 < 0) return 0; return s->m_4; }\n','static inline Sn* nxt(Sn* s) { return s->m_4->m_8 >= 0 ? s->m_4 : 0; }\n','static inline Sn* nxt(Sn* s) { Sn* r = 0; if (s->m_4->m_8 >= 0) r = s->m_4; return r; }\n']
B=['int n = 0; for (Sn* s = nxt(&g_01538a80_.m_12); s; s = nxt(s)) { STORE } return n;','int n = 0; Sn* s = &g_01538a80_.m_12; while ((s = nxt(s)) != 0) { STORE } return n;','int n = 0; Sn* s = &g_01538a80_.m_12; while (s->m_4->m_8 >= 0) { s = s->m_4; STORE } return n;','int n = 0; if (g_01538a80_.m_12.m_4->m_8 >= 0) { Sn* s = g_01538a80_.m_12.m_4; for (;;) { STORE if (s->m_4->m_8 < 0) break; s = s->m_4; } } return n;']
for b in B:
  for i in (IN if 'nxt' in b else IN[:1]):
    for st in ('*o++ = s; n++;','o[n] = s; n++;','n++; *o++ = s;','o[n++] = s;'):
        O.append(D+i+'int f(Sn** o) { %s }\n// as ._Z1fPP2Sn 00a93740\n'%b.replace('STORE',st))
go('00a93740',O)
print('----')
O=[]
D='struct Sn { u32 m_0; u32 m_4; int m_8; }; struct G1 { int a, b, c; Sn m_12; }; extern G1 g_01538a80_;\n#define P(x) ((Sn*)(x))\n'
B=['int n = 0; if (P(g_01538a80_.m_12.m_4)->m_8 >= 0) { Sn* s = P(g_01538a80_.m_12.m_4); for (;;) { STORE int v = P(s->m_4)->m_8; s = P(s->m_4); if (v < 0) break; } } return n;',
'int n = 0; if (P(g_01538a80_.m_12.m_4)->m_8 >= 0) { Sn* s = P(g_01538a80_.m_12.m_4); do { STORE s = P(s->m_4); } while (s->m_8 >= 0); } return n;',
'int n = 0; Sn* s = &g_01538a80_.m_12; while (P(s->m_4)->m_8 >= 0) { s = P(s->m_4); STORE } return n;',
'int n = 0; u32 s; for (s = g_01538a80_.m_12.m_4; P(s)->m_8 >= 0; s = P(s)->m_4) { STORE } return n;',
'int n = 0; Sn* s = P(g_01538a80_.m_12.m_4); if (P(g_01538a80_.m_12.m_4)->m_8 >= 0) { do { STORE int v = P(s->m_4)->m_8; s = P(s->m_4); if (v < 0) break; } while (1); } return n;']
for sig,m in (('Sn** o','PP2Sn'),('u32* o','Pj'),('u32 o','j')):
  for b in B:
    for st in ('*o++ = X; n++;','o[n] = X; n++;','*o = X; n++; o++;','n++; *o++ = X;'):
        x=st.replace('X','(Sn*)s' if sig=='Sn** o' else '(u32)s')
        if sig=='u32 o': x=x.replace('*o++ =','*(u32*)o =').replace('*o =','*(u32*)o =').replace('o++;','')+' o += 4;' 
        if 'o[n]' in x and sig=='u32 o': x='((u32*)o)[n] = (u32)s; n++;'
        O.append(D+'int f(%s) { %s }\n// as ._Z1f%s 00a93740\n'%(sig,b.replace('STORE',x),m))
print(len(O)); go('00a93740',O[:20]);go('00a93740',O[20:40]);go('00a93740',O[40:])
