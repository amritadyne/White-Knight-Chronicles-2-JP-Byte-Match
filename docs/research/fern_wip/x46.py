exec(open('/tmp/claude-0/s/551377546439/scratchpad/x45.py').read().split("SFv=")[0])
from alt2 import *
import itertools
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00dcd51c.cpp').read()
i=s.index('void BA::m('); B=s[i:s.index('// as')]
s2=open('/tmp/claude-0/s/551377546439/scratchpad/hkok/00dceb28.cpp').read()
pre=lambda t:t[:t.index('struct Mg;')]
# take everything of the matched sibling, swap in CC and the two-collector call
CCd=re.search(r'struct CC : PC .*?b1\(\); \};',s).group(0); Cpd='struct Cp { hkV p, n; }; '
i2=s2.index('static inline void sq('); H=s2[:i2]
H=re.sub(r'struct CC : PC .*?b1\(\); \};',lambda m:CCd,H,count=1).replace('void m(const Cd& a, const Cd& b, const In& i, PC& o)','void m(const Cd& a, const Cd& b, const In& i, PC& o, PC* e)')
P0=[]
for b in ('((BA*)t_)->','((BA*)this)->',''):
  for d in ('const Sh* s = a.m_0; Cd c(&a, a.m_8); c.ss(s->m_16, (u32)-1); CC f; { ','CC f; { const Sh* s = a.m_0; Cd c(&a, a.m_8); c.ss(s->m_16, (u32)-1); ','const Sh* s = a.m_0; Cd c(&a, a.m_8); CC f; { c.ss(s->m_16, (u32)-1); '):
    body='tl("LthkpBvAgent", "StcheckBvShape"); '+d+'@m_12->lc(c, b, i, f, &f); if (f.m_8) { tm("Stchild"); c.ss(s->m_24, 0); if (!@m_16) { Mg* m = @m_8; @m_16 = i.m_0->ne(c, b, i, m); } @m_16->lc(c, b, i, o, e); } } tm("Et"); '.replace('@',b)
    if 't_' in b: P0.append('static inline void sq(const BA* t_, const Cd& a, const Cd& b, const In& i, PC& o, PC* e) { '+body+'}\nvoid BA::m(const Cd& a, const Cd& b, const In& i, PC& o, PC* e) { sq(this, a, b, i, o, e); }\n')
    else: P0.append('void BA::m(const Cd& a, const Cd& b, const In& i, PC& o, PC* e) { '+body+'}\n')
tail=s[s.index('// as'):]
W=[H+p+tail for p in P0]
open('build/try/q_e.cpp','w').write(W[0])
R('00dcd51c',[(s,W)])
