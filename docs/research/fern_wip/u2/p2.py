import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/p1.py').read(); exec(t[:t.index("SN='typedef")])
ty=[('struct Nd { Nd* m_0; Nd* m_4; int m_8; }; struct Sn : Nd { int m_12; };','(Sn*)','Nd*','s->m_8'),
('struct Nd { Nd* m_0; Nd* m_4; int m_8; }; struct Sn { Nd n; int m_12; };','(Sn*)','Nd*','s->n.m_8'),
('struct Sn { void* m_0; void* m_4; int m_8; };','(Sn*)','void*','s->m_8'),
('struct Sn { u32 m_0; u32 m_4; int m_8; };','(Sn*)','u32','s->m_8'),
('struct Nd { Nd* m_0; Nd* m_4; int m_8; }; struct Sn : Nd { int m_12; };','(Sn*)','Nd*','((Nd*)s)->m_8')]
O=[]
for d,c,n,tst in ty:
    nx='s->n.m_4' if 'Nd n;' in d else 's->m_4'
    H=d+' struct G1 { u32 z[2]; %s m_8; u32 y; %s m_16; }; extern G1 g_01538a80_;\n'%(n,n)
    for b in ('int n = 0; for (Sn* s = (Sn*)g_01538a80_.m_16; T >= 0; s = (Sn*)N) { *o++ = s; n++; } return n;','int n = 0; Sn* s = (Sn*)g_01538a80_.m_16; while (T >= 0) { o[n++] = s; s = (Sn*)N; } return n;'):
        O.append(H+'int f(Sn** o) { %s }\n// as ._Z1fPP2Sn 00a93740\n'%b.replace('T',tst).replace('N',nx))
go('00a93740',O)
