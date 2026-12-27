from rf1 import *
import tryd,itertools,sys
s0=open(S+'/u2/rk11.py').read(); exec(s0[s0.index("h='''"):s0.index("V=[]")])
for a,b in (('TH',''),('MT','void*'),('LL','void lk() { fn_0105af08(x, 0); } void ul() { fn_0105af28(x); }'),('HT','u32'),('HM','u32'),('ST','void*'),('CS','')): h=h.replace(a,b)
E='fn_00bcdc80("global SharedBuffer object!!! "); __asm__ volatile ("tw 31,1,1");'
C=['g_m.lk(); if (fn_00b31d50(s->m_44) != 0) { fn_00b3227c(s); } else { EE fn_00b3227c(s); } g_m.ul();',
'g_m.lk(); if (fn_00b31d50(s->m_44) != 0) { fn_00b3227c(s); g_m.ul(); } else { EE fn_00b3227c(s); g_m.ul(); }',
'g_m.lk(); int r = fn_00b31d50(s->m_44); if (r == 0) { EE } if (r == 0) fn_00b3227c(s); else fn_00b3227c(s); g_m.ul();',
'g_m.lk(); if (fn_00b31d50(s->m_44) == 0) { EE } if (s != 0) { fn_00b3227c(s); } g_m.ul();',
'g_m.lk(); if (fn_00b31d50(s->m_44) == 0) { EE } Sb* t = s; for (int i = 0; i < 1; i++) fn_00b3227c(t); g_m.ul();',
'g_m.lk(); if (fn_00b31d50(s->m_44) == 0) { EE } fn_00b3227c(s); s = 0; g_m.ul();',
'g_m.lk(); if (fn_00b31d50(s->m_44) == 0) { EE } Sb* t = s; if (t != s) t = 0; fn_00b3227c(t); g_m.ul();',
'g_m.lk(); if (!fn_00b31d50(s->m_44)) { fn_00bcdc80("global SharedBuffer object!!! "); if (s) __asm__ volatile ("tw 31,1,1"); else __asm__ volatile ("tw 31,1,1"); } fn_00b3227c(s); g_m.ul();',
'void* v = s; g_m.lk(); if (fn_00b31d50(s->m_44) == 0) { EE } fn_00b3227c(v); g_m.ul();',
'g_m.lk(); if (fn_00b31d50(s->m_44) == 0) { EE } __asm__ volatile ("" : : "r"(s)); fn_00b3227c(s); g_m.ul();']
V=[h+'void f(Sb* s) { '+c.replace('EE',E)+' }\n// as ._Z1fP2Sb 00b2f3c0\n' for c in C]
r=tryd.score('00b2f3c0',V,['-O3']); print([x[0] for x in r])
for i in range(len(V)):
  if 0<r[i][0]<12 or i in(0,): print(i,'; '.join(r[i][1])[:700])
