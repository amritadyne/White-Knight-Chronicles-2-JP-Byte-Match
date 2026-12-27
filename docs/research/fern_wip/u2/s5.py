import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/r4.py').read(); T4r=t; exec(t[:t.index("r=bat.score")]) 
t=open(S+'/u2/s2.py').read(); exec(t[t.index("print('--80b10')"):t.index("go('00a80b10',P)")])
for i in (3,4,0): go('00a80b10',[P[i]])
SS=P[3]
# a80a70 again, one at a time
t=T4r; b1=b0
PO='static inline Fb* pop(Fb** l) { Fb* b = *l; if (b) *l = b->m_0; return b; } static inline void push(Fb** l, Fb* b) { b->m_0 = *l; *l = b; }\n'
for u in (UL,UL2):
  for q in ('while (s->m_32) { Fb* b = s->m_32; s->m_32 = b->m_0; b->m_0 = g_01534b84_.m_16; g_01534b84_.m_16 = b; g_01534b84_.m_12++; }','while (s->m_32) { Fb* b = s->m_32; *(Fb**)&s->m_32 = *(Fb**)b; *(Fb**)b = g_01534b84_.m_16; g_01534b84_.m_16 = b; g_01534b84_.m_12++; }','while (Fb* b = s->m_32) { s->m_32 = *(Fb**)b; *(Fb**)b = g_01534b84_.m_16; g_01534b84_.m_16 = b; g_01534b84_.m_12++; }'):
    go('00a80a70',[b1+u+INS+'void f(int i) { Bs* s = &g_01534b84_.m_20[i]; %s unl(s); ins(s, &g_01534b84_.m_44); }\n// as ._Z1fi 00a80a70\n'%q])
# seq alloc
H9='typedef long long s64;\n'+ND+N2+'struct Sq : Nd { int m_12; void* m_16; Nd m_20; int m_32, m_36, m_40, m_44; }; struct Gq { int z0; Nd m_4; int m_16; int z20; int m_24_; }; struct Gz { int z0; Nd m_4; Nd m_16; char z28[16]; Nd m_44; }; Gz g_01538acc_;\n'+E0 if 'E0' in dir() else ''
