from alt2 import R
import re
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00dcd02c.cpp').read()
i=s.index('const Sh* s = a.m_0;'); j=s.index('FC f;',i); T=s[i:j]
G=['i.m_0->ge(c.m_0->m_12, t)','i.m_0->ge(s->m_16->m_12, t)','i.m_0->ge(c.m_0->m_12, b.m_0->m_12)']
D=['const Sh* s = a.m_0; Cd c(&a, a.m_8); const int t = b.m_0->m_12; c.ss(s->m_16, (u32)-1); ','const Sh* s = a.m_0; Cd c(&a, a.m_8); c.ss(s->m_16, (u32)-1); const int t = b.m_0->m_12; ','const Sh* s = a.m_0; const Sh* u = b.m_0; Cd c(&a, a.m_8); c.ss(s->m_16, (u32)-1); const int t = u->m_12; ','const Sh* s = a.m_0; Cd c(&a, a.m_8); c.ss(s->m_16, (u32)-1); ']
F=['Fp fn = %s.f1; ','const Di* d = i.m_0; Fp fn = d->ge(c.m_0->m_12, t).f1; ','const int u1 = c.m_0->m_12; Fp fn = i.m_0->ge(u1, t).f1; ','const int u1 = c.m_0->m_12; const int u2 = t; Fp fn = i.m_0->ge(u1, u2).f1; ','const Di& d = *i.m_0; Fp fn = d.ge(c.m_0->m_12, t).f1; ','Fp fn = gt1(i, c, b); ']
R('00dcd02c',[(T,[d+(f%'i.m_0->ge(c.m_0->m_12, t)' if '%' in f else f) for d in D[:3] for f in F[:5]]),('void f(const Cd& a',['static inline Fp gt1(const In& i, const Cd& a, const Cd& b) { return i.m_0->ge(a.m_0->m_12, b.m_0->m_12).f1; }\nvoid f(const Cd& a']),
 ('const Cd& b, const In& i, PC& o) {',['const Cd& b, const In& i_, PC& o) { const In& i = i_;','const Cd& b_, const In& i, PC& o) { const Cd& b = b_;'])])
