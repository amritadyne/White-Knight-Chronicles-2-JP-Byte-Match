import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/s2.py').read(); T2s=t; exec(t[:t.index("for v in VEC:")]); t=T2s
H=H.replace('Cx { void* m_0;','Cx { void* m_0;')
B0='*(vector float*)c = (vector float){0, 0, 0, 0}; c->m_0 = c->m_16; c->m_4 = n; c->m_8 = 0; c->m_12 = a;'
E('00a8a16c','int a, int n','ii',['Cx* c = (Cx*)fn_00aa6780(n + 16, 1); if (c) { %s return c; } %s stub_00a89d50(0); return 0;'%(B0,LG),'Cx* c = (Cx*)fn_00aa6780(n + 16, 1); if (!c) { %s stub_00a89d50(0); return 0; } %s return c;'%(LG,B0)],'Cx*')
fm="couldn't append tag slot (%d,%d)\\n"
H=E0+'struct Aq { char z[40]; int m_40[10]; short* m_80; int m_84; char y[16]; int m_104, m_108, m_112, m_116; char w[56]; }; struct A2 { Aq q[2]; }; extern A2 g_01537780_;\n'
G='g_01537780_.q'
E('00a90388','int x','i',[('if (G[0].m_84 <= G[1].m_112) { %s return; } '%LOG('sgxps3ps3.c',1922,fm,'G[1].m_112','x')+q).replace('G[',G+'[') for q in ('G[0].m_80[G[1].m_104] = x; G[1].m_104 = (G[1].m_104 + 1) % G[0].m_84; G[1].m_112++; G[1].m_40[G[1].m_116]++;','G[1].m_40[G[1].m_116]++; G[0].m_80[G[1].m_104] = x; G[1].m_112++; G[1].m_104 = (G[1].m_104 + 1) % G[0].m_84;')])
H='typedef long long s64; typedef unsigned long long u64; struct Tt { char z0[48]; s64 m_48[2122]; int m_17024; char z17028[2068]; int m_19096; char z19100[1124]; u32 m_20224; union { int m_20228; struct { unsigned short q, m_20230; } h; }; };\n'
E('00a90180','Tt* s','P2Tt',['s->m_48[s->m_17024 * 16 + 82] = s->h.m_20230 | 0x30000; s->m_20224 += (s->m_20228 + 3) & ~3; '+q for q in ('if (s->m_17024 > 0 && s->m_48[s->m_17024 * 16 + 64] >= 0) { s->m_19096 += 3; s->m_17024++; } else { s->m_19096 += 2; s->m_17024++; }','int i = s->m_17024; if (i > 0 && s->m_48[i * 16 + 64] >= 0) { s->m_19096 += 3; } else { s->m_19096 += 2; } s->m_17024 = i + 1;','int n = 2; if (s->m_17024 > 0 && s->m_48[s->m_17024 * 16 + 64] >= 0) n = 3; s->m_17024++; s->m_19096 += n;','int i = s->m_17024++; if (i > 0 && s->m_48[i * 16 + 64] >= 0) s->m_19096 += 3; else s->m_19096 += 2;')])
exec(t[t.index("H=E0+'struct V9"):t.index("O=[]\nfor z in ('memset")].replace('V9 m_100;','char m_100[40];'))
O=[]
for z in ('memset(D, 0, 40);','V9 e = {0}; *(V9*)D = e;','V9* q = (V9*)D; q->m_0 = q->m_4 = q->m_8 = q->m_12 = q->m_16 = q->m_20 = q->m_24 = q->m_28 = q->m_32 = q->m_36 = 0;','void** q = (void**)D; for (int i = 0; i < 10; i++) q[i] = 0;'):
  for c in ('p->m_4 && p->m_20 && p->m_28 && p->m_32 && p->m_36',):
    for d in ('*(V9*)D = *p;','memcpy(D, p, 40);','V9* d = (V9*)D; *d = *p;'):
      O+=[('if (p) { if (%s) { %s } else { %s } } else { %s }'%(c,d,L2,z)).replace('D','g_01534b84_.m_100'),('V9* D = (V9*)g_01534b84_.m_100; if (p) { if (%s) { %s } else { %s } } else { %s }'%(c,d,L2,z)) if 'V9* d' not in d else '']
O=[o for o in O if o]
H=H.replace('extern "C" void* memset','extern "C" void* memcpy(void*, const void*, unsigned long); extern "C" void* memset')
E('00a8010c','V9* p','P2V9',O)
t=open(S+'/u2/s2.py').read(); exec(t[t.index("t=open(S+'/u2/r4.py')"):t.index("go('00a80b10',P)")])
x,D=bat.score('00a80b10',[P[3]]); bat.show('00a80b10',D[0],900)
