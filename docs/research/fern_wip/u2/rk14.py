s0=open(__import__('os').environ['S']+'/u2/rk13.py').read(); exec(s0[:s0.index("r=tryd.score")].replace("print(","0 and print("))
DEC=['int n; fn_0105b108(&rw_); n = --s->m_16; fn_0105b068(&rw_); if (n == 0) IN','struct_','fn_0105b108(&rw_); int o = s->m_16; s->m_16 = o - 1; fn_0105b068(&rw_); if (o == 1) IN','if (dc(&s->m_16) == 0) IN','if (dc2(&s->m_16) == 1) IN','if (dc3(s) == 0) IN','if (s->rel()) IN']
hh=h.replace('void ck()','bool rel() { fn_0105b108(&rw_); int n = --m_16; fn_0105b068(&rw_); return n == 0; } void ck()').replace('struct Sb {','extern u32 rw_; struct Sb {',1) 
hh=hh.replace('Sb* q0','static inline int dc(int* p) { fn_0105b108(&rw_); int n = --*p; fn_0105b068(&rw_); return n; } static inline int dc2(int* p) { fn_0105b108(&rw_); int n = (*p)--; fn_0105b068(&rw_); return n; } static inline int dc3(Sb* s) { fn_0105b108(&rw_); int n = --s->m_16; fn_0105b068(&rw_); return n; }\nSb* q0')
V=[];N=[]
INL=['{ '+c.replace('EE',E)+' }' for c in ('g_m.lk(); if (fn_00b31d50(s->m_44) == 0) { EE } fn_00b3227c(s); g_m.ul();','Mx* m = &g_m; m->lk(); if (fn_00b31d50(s->m_44) == 0) { EE } fn_00b3227c(s); m->ul();')]+['rl(s);','s->rl2();']
hh=hh.replace('void ck()','void rl2(); void ck()')+'inline void Sb::rl2() { g_m.lk(); dst(); g_m.ul(); }\nstatic inline void rl(Sb* s) { g_m.lk(); s->dst(); g_m.ul(); }\n'
for d in DEC:
  if d=='struct_': continue
  for il in INL: V.append(hh+'void f(Sb* s) { '+d.replace('IN',il)+' }\n// as ._Z1fP2Sb 00b2f4a0\n'); N.append((d,il[:30]))
r=tryd.score('00b2f4a0',V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:1500])
