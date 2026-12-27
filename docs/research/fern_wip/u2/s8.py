import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/s7.py').read(); T7s=t; exec(t[:t.index("I2='ini")]); t=T7s
IS=['static inline void ini(Nd* s) { s->m_0 = s; s->m_4 = s; s->m_12 = 0; s->m_8 = -1; }\n','static inline void ini(Nd* s) { s->m_4 = s; s->m_0 = s; s->m_8 = -1; s->m_12 = 0; }\n','static inline void ini(Nd* s) { s->m_0 = s->m_4 = s; s->m_8 = -1; s->m_12 = 0; }\n','static inline void ini(Nd* s) { s->m_0 = s->m_4 = s; s->m_12 = 0; s->m_8 = -1; }\n','static inline void ini(Nd* s) { s->m_8 = -1; s->m_12 = 0; s->m_0 = s->m_4 = s; }\n']
A='Nd* s0 = g_01538acc_.m_20.m_4; Sq* s; if (s0->m_8 >= 0) s = (Sq*)s0; else s = 0; if (!s) { %s return -1; } %s unl(s); ins(s, &g_01538acc_.m_4); return s->m_8;'
O=[]
for i in IS:
  for e in ('ini(&s->m_20); s->m_12 = 1; s->m_16 = p; s->m_36 = s->m_40 = s->m_44 = 0;','s->m_12 = 1; s->m_16 = p; s->m_36 = s->m_40 = s->m_44 = 0; ini(&s->m_20);','s->m_12 = 1; ini(&s->m_20); s->m_16 = p; s->m_44 = 0; s->m_36 = 0; s->m_40 = 0;','s->m_16 = p; ini(&s->m_20); s->m_12 = 1; s->m_36 = 0; s->m_40 = 0; s->m_44 = 0;','s->m_16 = p; s->m_12 = 1; ini(&s->m_20); s->m_36 = 0; s->m_40 = 0; s->m_44 = 0;','s->m_16 = p; s->m_12 = 1; s->m_36 = 0; s->m_40 = 0; s->m_44 = 0; ini(&s->m_20);'):
    k=BQ%''; a=k.index('static inline void ini'); b=k.index('\n',a)+1; k=k[:a]+i+k[b:]
    O.append(k+UL+INS+'int f(void* p) { %s }\n// as ._Z1fPv 00a9b758\n'%(A%(LG2('sgxseq.c',268,'empty sequence slot\\n'),e)))
go('00a9b758',O)
t=T7s
i=t.index("H='struct Cm { int m_0, m_4, m_8; int z[13]; };"); j=t.index("H=BQ%'extern '+'extern \"C\" { int fn_00a79c40")
for z in ('5','6','7'): exec(t[i:j].replace('z[13]','z[%s]'%z)); 
i=t.index("H=SN+stub('void','stub_00a9db64'"); SN0=open(S+'/u2/p1.py').read(); exec(SN0[SN0.index("SN='typedef"):SN0.index("F='\"d:")]); exec(t[i:].replace("s->m_52 = 0.0f; s->m_48 = 0.0f;","s->m_48 = 0.0f; s->m_52 = 0.0f;"))
