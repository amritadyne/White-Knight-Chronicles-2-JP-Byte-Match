import os,re,itertools
S=os.environ['S']
exec(open(S+'/u2/i.py').read().split('# record writers')[0])
O=[]
D='struct Sn { Sn* m_0; Sn* m_4; int m_8; }; struct G1 { Sn* z0; Sn* m_4; Sn* m_8; Sn* m_12; Sn* m_16; }; extern G1 g_01538a80_;\n'
IN='static inline Sn* fst() { return g_01538a80_.m_16; } static inline Sn* nxt(Sn* s) { return s->m_4; } static inline int ok(Sn* s) { return s->m_8 >= 0; }\n'
IN2='struct Li { Sn* p; int ok() { return p->m_8 >= 0; } void nx() { p = p->m_4; } Li(Sn* q) : p(q) {} };\n'
B=['int n = 0; for (Sn* s = fst(); ok(s); s = nxt(s)) { STORE } return n;',
'int n = 0; for (Li i(g_01538a80_.m_16); i.ok(); i.nx()) { Sn* s = i.p; STORE } return n;',
'int n = 0; Sn* s = g_01538a80_.m_16; for (;;) { if (s->m_8 < 0) break; STORE s = s->m_4; } return n;',
'int n = 0; Sn* s; for (s = g_01538a80_.m_16; s->m_8 >= 0; ) { STORE Sn* t = s->m_4; s = t; } return n;',
'int n = 0; Sn* t = g_01538a80_.m_16; while (t->m_8 >= 0) { Sn* s = t; STORE t = s->m_4; } return n;',
'int n = 0; Sn* t; for (Sn* s = g_01538a80_.m_16; s->m_8 >= 0; s = t) { t = s->m_4; STORE } return n;',
'int n = 0; volatile int z; Sn* s = g_01538a80_.m_16; if (s->m_8 >= 0) do { STORE s = s->m_4; } while (s->m_8 >= 0); return n;',
'int n = 0; u32 s = (u32)g_01538a80_.m_16; while (((Sn*)s)->m_8 >= 0) { STORE s = (u32)((Sn*)s)->m_4; } return n;'.replace('STORE','STORE'),
'int n = 0; Sn* s = g_01538a80_.m_16; while ((int)s->m_8 >= 0) { STORE s = *(Sn**)((char*)s + 4); } return n;']
for b in B:
    for st in ('*o++ = s; n++;','o[n] = s; n++;','n++; *o++ = s;','*o = s; o++; n++;','n++; *o = s; o++;'):
        if 'u32 s' in b: st=st.replace('= s','= (Sn*)s')
        O.append(D+IN+IN2+'int f(Sn** o) { %s }\n// as ._Z1fPP2Sn 00a93740\n'%b.replace('STORE',st))
for fl in ('-O2','-O2 -fno-gcse','-O2 -fno-strict-aliasing','-O2 -fno-tree-pre -fno-gcse','-O2 -fno-tree-copy-prop','-O2 -fno-tree-ter','-O1','-Os'):
    bat.FL=fl; os.environ['FL']=fl
    try:
        x,_=bat.score('00a93740',O); print(fl,x)
    except Exception as e: print(fl,e)
