from alt2 import R
import re
SFv=['SF(BC& o) : m_8(o) {} virtual ~SF() {}']
R('00dce070',[('SF(BC& o) : m_8(o) {}',SFv),('const Sh* s = a.m_0; Cd c(&a, a.m_8);',['Cd c(&a, a.m_8); const Sh* s = a.m_0;'])])
R('00dcde10',[('const Sh* s = a.m_0; Cd c(&a, a.m_8);',['Cd c(&a, a.m_8); const Sh* s = a.m_0;']),('(*i.m_0).ge(c.m_0->m_12, t).f1(c',['i.m_0->ge(c.m_0->m_12, t).f1(c'])])
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00dcd51c.cpp').read()
i=s.index('void BA::m('); B=s[i:s.index('// as')]; print(B)
V=[]
hd=B[:B.index('{')]; body=B[B.index('{'):]
def pre(b,p):
    for n in ('m_12','m_16','m_8)','m_8;'):
        b=re.sub(r'(?<![\w.>])'+re.escape(n),p+n,b)
    return b
body2=body.replace('f.m_8','f.m_Q')
st='static inline void sq(const BA* t_, const Cd& a, const Cd& b, const In& i, PC& o, PC* e) '+pre(body2,'((BA*)t_)->').replace('m_Q','m_8')+'\n'+hd+'{ sq(this, a, b, i, o, e); }\n'
D=['const Sh* s = a.m_0; Cd c(&a, a.m_8); c.ss(s->m_16, (u32)-1); CC f; { ','Cd c(&a, a.m_8); const Sh* s = a.m_0; c.ss(s->m_16, (u32)-1); CC f; { ','CC f; { const Sh* s = a.m_0; Cd c(&a, a.m_8); c.ss(s->m_16, (u32)-1); ','Cd c(&a, a.m_8); CC f; { const Sh* s = a.m_0; c.ss(s->m_16, (u32)-1); ','const Sh* s = a.m_0; CC f; { Cd c(&a, a.m_8); c.ss(s->m_16, (u32)-1); ','const Sh* s = a.m_0; Cd c(&a, a.m_8); CC f; { c.ss(s->m_16, (u32)-1); ','CC f; const Sh* s = a.m_0; { Cd c(&a, a.m_8); c.ss(s->m_16, (u32)-1); ']
m=re.search(r'"StcheckBvShape"\); (.*?)m_12->',body).group(1); print(m)
cre=re.search(r'if \(!m_16\) \{.*?\} ',body).group(0); print(cre)
C=['if (!m_16) { Mg* m = m_8; m_16 = i.m_0->ne(c, b, i, m); } ','if (!m_16) { m_16 = i.m_0->ne(c, b, i, m_8); } ']
ne=re.search(r'inline Ag\* Di::ne.*?\) const \{(.*?) \} static',s).group(1); print(ne)
N=[' return m_2464[nt(a.m_0->m_12, b.m_0->m_12, i.m_80)].f0(a, b, i, m);',' const int x = a.m_0->m_12; const int y = b.m_0->m_12; int t; if (i.m_80) t = m_1440[x][y]; else t = m_416[x][y]; return m_2464[t].f0(a, b, i, m);',' return m_2464[nt(a.m_0->m_12, b.m_0->m_12, i)].f0(a, b, i, m);']
import itertools
import alt2
Bs=[B.replace(m,d).replace(cre,c) for d in D for c in C]
cd=re.search(r'\{ (m_12 = p; m_8 = t;|m_8 = t; m_12 = p;) \}',s)
R('00dcd51c',[(ne+' } static',[n+' } static' for n in N]),(B,Bs),(cd.group(0),['{ m_12 = p; m_8 = t; }','{ m_8 = t; m_12 = p; }'])])
