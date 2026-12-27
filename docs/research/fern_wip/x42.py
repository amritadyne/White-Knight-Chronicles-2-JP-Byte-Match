from alt2 import R
import re
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00dcd02c.cpp').read()
i=s.index('void f(const Cd& a'); B=s[i:s.index('// as')]
V=[]
V.append(B.replace('fn(c, b, i, &f)','fn(c, b, *(&i), &f)'))
V.append(B.replace('const Sh* s = a.m_0;','const In& j = i; const Sh* s = a.m_0;').replace('fn(c, b, i,','fn(c, b, j,').replace('(c, b, i, &o)','(c, b, j, &o)'))
V.append(B.replace('i.m_0->ge(c.m_0->m_12, t).f1','gd(i).ge(c.m_0->m_12, t).f1').replace('void f(','static inline const Di& gd(const In& i) { return *i.m_0; }\nvoid f('))
V.append(B.replace('i.m_0->ge(c.m_0->m_12, t).f1','gd(&i).ge(c.m_0->m_12, t).f1').replace('void f(','static inline const Di& gd(const In* i) { return *i->m_0; }\nvoid f('))
V.append(B.replace('FC f; fn(c, b, i, &f); if (f.m_4)','FC f; ca(fn, c, b, i, f); if (f.m_4)').replace('void f(','static inline void ca(Fp fn, const Cd& c, const Cd& b, const In& i, FC& f) { fn(c, b, i, &f); }\nvoid f('))
V.append(B.replace('void f(','static inline void g(').replace('\n','')+'\nvoid f(const Cd& a, const Cd& b, const In& i, PC& o) { g(a, b, i, o); }\n')
V.append(B.replace('(*i.m_0)','(*(&i)->m_0)').replace('i.m_0->','(&i)->m_0->'))
V.append(B.replace('fn(c, b, i, &f)','fn(c, b, (const In&)*&i, &f)').replace('const int t = b.m_0->m_12;','const Sh* bs = b.m_0; const int t = bs->m_12;'))
V.append(B.replace('const Sh* s = a.m_0;','const Sh* bs = b.m_0; const Sh* s = a.m_0;').replace('t = b.m_0->m_12','t = bs->m_12'))
V.append(B.replace('const Cd& b, const In& i, PC& o)','const Cd& b, const In& i, PC& o)').replace('if (f.m_4) {','const bool h = f.m_4; if (h) {'))
R('00dcd02c',[(B,V)])
