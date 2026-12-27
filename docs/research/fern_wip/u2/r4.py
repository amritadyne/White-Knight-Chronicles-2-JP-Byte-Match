import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/r3.py').read(); T1r=t; exec(t[:t.index("b0=base\n")]); t=T1r
b0=base
LL='if (g_0141b690_[0] & 2) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxfilestr.c", 400, "empty memory stream slot (%X, %d, %d)\\n", p, a, b);'
INI='s->m_16 = (u32)p; s->m_20 = a; s->m_24 = b; s->m_32 = 0; s->m_28 = 0;'
O=[]
for u in (UL,UL2,'static inline void unl(Nd* s) { Nd* p = s->m_0; if (s != p) { p->m_4 = s->m_4; Nd* q = s->m_4; s->m_4 = s; q->m_0 = p; s->m_0 = s; } }\n'):
  for b in ('Nd* s0 = g_01534b84_.m_44.m_4; Bs* s = (Bs*)s0; if (s0->m_8 >= 0) { INI unl(s); ins(s, &g_01534b84_.m_28); return s->m_8; } LL return -1;',
  'Bs* s = 0; Nd* s0 = g_01534b84_.m_44.m_4; if (s0->m_8 >= 0) s = (Bs*)s0; if (!s) { LL return -1; } INI unl(s); ins(s, &g_01534b84_.m_28); return s->m_8;',
  'Bs* s = (Bs*)g_01534b84_.m_44.m_4; int r = s->m_8; if (r < 0) { LL return -1; } INI unl(s); ins(s, &g_01534b84_.m_28); return s->m_8;',
  'Bs* s = (Bs*)g_01534b84_.m_44.m_4; if (__builtin_expect(s->m_8 < 0, 0)) { LL return -1; } INI unl(s); ins(s, &g_01534b84_.m_28); return s->m_8;',
  'Bs* s = (Bs*)nx(&g_01534b84_.m_44); int r; if (s) { INI unl(s); ins(s, &g_01534b84_.m_28); r = s->m_8; } else { LL r = -1; } return r;',
  'Bs* s = nxt<Bs>(&g_01534b84_.m_44); if (s) { INI unl(s); ins(s, &g_01534b84_.m_28); } else { LL } return s ? s->m_8 : -1;'):
    for ex in ('','extern '):
      O.append(b0.replace('Gd g_01534b84_;',ex+'Gd g_01534b84_;')+u+INS+'int f(void* p, int a, int b) { %s }\n// as ._Z1fPvii 00a80b10\n'%b.replace('INI',INI).replace('LL',LL))
r=bat.score('00a80b10',O)[0]; print(r); go('00a80b10',[O[r.index(min(r))]]); 
x,D=bat.score('00a80b10',[O[4]]); bat.show('00a80b10',D[0],1800)
print('=====')
P=[]
for o in O[:12]:
    for s,m in (('int f(void* p, s64 a, s64 b)','_Z1fPvxx'),('int f(void* p, u32 a, u32 b)','_Z1fPvjj'),('int f(void* p, long a, long b)','_Z1fPvll')):
        for g in ('','noinline'):
            q=o.replace('int f(void* p, int a, int b)',s).replace('_Z1fPvii',m)
            if 'typedef long long s64' not in q: q='typedef long long s64;\n'+q
            if g: q=q.replace('extern "C" { void fn_00a7a920(int); int fn_00aa5d44(','extern "C" { void fn_00a7a920(int); void fn_00aa5d44(')
            P.append(q)
r=[]
for i in range(0,len(P),40): r+=bat.score('00a80b10',P[i:i+40])[0]
print(r); go('00a80b10',[P[r.index(min(r))]])
