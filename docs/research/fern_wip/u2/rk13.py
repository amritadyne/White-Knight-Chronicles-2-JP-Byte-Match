s0=open(__import__('os').environ['S']+'/u2/rk12.py').read(); exec(s0[:s0.index("r=tryd")])
print('; '.join(tryd.score('00b2f3c0',[V[1]],['-O3'])[0][1]))
C=['g_m.lk(); if (fn_00b31d50(s->m_44) != 0) { fn_00b3227c(s); g_m.ul(); return; } EE fn_00b3227c(s); g_m.ul();',
'g_m.lk(); if (fn_00b31d50(s->m_44) == 0) { EE fn_00b3227c(s); g_m.ul(); return; } fn_00b3227c(s); g_m.ul();',
'g_m.lk(); if (fn_00b31d50(s->m_44) == 0) { EE fn_00b3227c(s); g_m.ul(); } else { fn_00b3227c(s); g_m.ul(); }',
'Mx* m = &g_m; m->lk(); if (fn_00b31d50(s->m_44) == 0) { EE fn_00b3227c(s); m->ul(); } else { fn_00b3227c(s); m->ul(); }']
M=['struct Lc { Mx* m; Lc(Mx* p) : m(p) { m->lk(); } ~Lc() { m->ul(); } };\n','struct Lc { Mx& m; Lc(Mx& p) : m(p) { m.lk(); } ~Lc() { m.ul(); } };\n','struct Lc { Mx* m; bool b; Lc(Mx* p) : m(p), b(true) { m->lk(); } ~Lc() { if (b) m->ul(); } };\n']
V=[h+'void f(Sb* s) { '+c.replace('EE',E)+' }\n// as ._Z1fP2Sb 00b2f3c0\n' for c in C]
for i,m in enumerate(M):
  a='g_m' if i==1 else '&g_m'
  for th in (0,1):
    hh=h.replace('fn_00b31d50(u32)','fn_00b31d50(u32) throw()').replace('fn_00b3227c(void*)','fn_00b3227c(void*) throw()').replace('fn_00bcdc80(const char*)','fn_00bcdc80(const char*) throw()') if th else h
    V.append(hh+m+'void f(Sb* s) { Lc l('+a+'); s->dst(); }\n// as ._Z1fP2Sb 00b2f3c0\n')
r=tryd.score('00b2f3c0',V,['-O3']); print([x[0] for x in r])
