import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/s1.py').read(); T1s=t; exec(t[:t.index("H='typedef long long s64; typedef")]); t=T1s
VEC=['(vector float){0, 0, 0, 0}','(vector float)vec_splat_u32(0)','(vector float){0.0f, 0.0f, 0.0f, 0.0f}']
H=E0+'struct Cx { void* m_0; int m_4, m_8, m_12; vector float m_16[1]; }; extern "C" void* fn_00aa6780(int, int);\n'+stub('void','stub_00a89d50','void*')
LG=LOG('sgxps3.c',4202,'failed to create command context\\n')
O=[]
for v in VEC:
  for b in ('c->m_16[0] = V; c->m_0 = c->m_16; c->m_4 = n; c->m_8 = 0; c->m_12 = a;','c->m_0 = c->m_16; c->m_4 = n; c->m_8 = 0; c->m_12 = a; c->m_16[0] = V;','c->m_0 = c->m_16; c->m_16[0] = V; c->m_4 = n; c->m_8 = 0; c->m_12 = a;'):
    b=b.replace('V',v)
    O+=['Cx* c = (Cx*)fn_00aa6780(n + 16, 1); if (c) { %s return c; } %s stub_00a89d50(0); return 0;'%(b,LG),'Cx* c = (Cx*)fn_00aa6780(n + 16, 1); if (!c) { %s stub_00a89d50(0); return 0; } %s return c;'%(LG,b)]
E('00a8a16c','int a, int n','ii',O,'void*'); E('00a8a16c','int a, int n','ii',O,'Cx*')
exec(t[t.index("H=E0+'typedef unsigned long long u64; struct Aq"):t.index("H='typedef long long s64; struct Tq")].replace('m_216[g_01537780_.m_292]','m_176[g_01537780_.m_292 + 10]').replace('char z88[128]; int m_216[16];','char z88[88]; int m_176[26];'))
SC2=[SC,SC.replace('u32 a)','void* a)').replace('u32 r3','void* r3'),SC.replace('register u32 r3','register unsigned long long r3')]
for sc in SC2:
  for cst in (('u32','(u32)'),('void*','')):
    ty=cst[0]
    H=E0+'extern "C" { void fn_00aa47f0(void*); }\n'+sc+'struct Wm { %s m_0, %s m_4; };\n'%((ty,'') if ty=='u32' else (ty,'*'))
    H=H.replace('void* m_0, * m_4','void *m_0, *m_4').replace('u32 m_0,  m_4','u32 m_0, m_4')
    c='(void*)' if ('void* a' in sc and ty=='u32') else '(u32)' if ('u32 a' in sc and ty!='u32') else ''
    E('00a905b8','Wm* p','P2Wm',['if (p) { if (p->m_4) sc1(106, Cp->m_4); if (p->m_0) sc1(101, Cp->m_0); fn_00aa47f0(p); }'.replace('C',c)])
H=E0+'struct V9 { void *m_0, *m_4, *m_8, *m_12, *m_16, *m_20, *m_24, *m_28, *m_32, *m_36; }; struct Ge { char z[100]; V9 m_100; }; extern Ge g_01534b84_; extern "C" void* memset(void*, int, unsigned long);\n'
L2=LOG('sgxfilestr.c',728,'invalid replace file stream functions\\n')
O=[]
for z in ('memset(&g_01534b84_.m_100, 0, 40);','V9 e = {0}; g_01534b84_.m_100 = e;','V9* q = &g_01534b84_.m_100; q->m_0 = q->m_4 = q->m_8 = q->m_12 = q->m_16 = q->m_20 = q->m_24 = q->m_28 = q->m_32 = q->m_36 = 0;'):
    c='p.m_4 && p.m_20 && p.m_28 && p.m_32 && p.m_36'
    O+=['if (&p) { if (%s) g_01534b84_.m_100 = p; else { %s } } else { %s }'%(c,L2,z),'if (!&p) { %s return; } if (%s) { g_01534b84_.m_100 = p; return; } %s'%(z,c,L2),'if (!&p) { %s return; } if (!p.m_4 || !p.m_20 || !p.m_28 || !p.m_32 || !p.m_36) { %s return; } g_01534b84_.m_100 = p;'%(z,L2)]
E('00a8010c','const V9& p','RK2V9',O); E('00a8010c','V9* p','P2V9',[o.replace('&p','p').replace('p.','p->').replace('= p;','= *p;') for o in O])
# 80b10
t=open(S+'/u2/r4.py').read(); exec(t[:t.index("r=bat.score")]) 
print('--80b10'); P=[]
for o in O[2:4]+O[8:12]:
  if 'typedef long long s64' not in o: o='typedef long long s64;\n'+o
  o=o.replace('int f(void* p, int a, int b)','int f(void* p, s64 a, s64 b)').replace('_Z1fPvii','_Z1fPvxx').replace('s->m_32 = 0; s->m_28 = 0;','s->m_28 = 0; s->m_32 = 0;')
  P+=[o,o.replace('return -1; } s->','return ~0; } s->'),o.replace('} return -1','return -1; } return -1')]
  P+=[o.replace('Bs* s = 0; Nd* s0 = g_01534b84_.m_44.m_4; if (s0->m_8 >= 0) s = (Bs*)s0; if (!s)',x) for x in ('Nd* s0 = g_01534b84_.m_44.m_4; Bs* s; if (s0->m_8 >= 0) s = (Bs*)s0; else s = 0; if (!s)','Bs* s = (Bs*)nx(&g_01534b84_.m_44); if (!s)','Bs* s = nxt<Bs>(&g_01534b84_.m_44); if (!s)')]
go('00a80b10',P)
