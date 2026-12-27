from alt2 import R
import re
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00dcd02c.cpp').read()
i=s.index('void f(const Cd& a'); print(s[i:])
H=re.search(r'void f\([^)]*\) \{( const [^=]*= \w+_;)?',s).group(0)
P=[' const In& i, PC& o) {',]
hs=['void f(const Cd& a, const Cd& b, const In& i, PC& o) {','void f(const Cd& a, const Cd& b, const In& i_, PC& o) { const In& i = i_;','void f(const Cd& a, const Cd& b_, const In& i, PC& o) { const Cd& b = b_;','void f(const Cd& a, const Cd& b_, const In& i_, PC& o) { const In& i = i_; const Cd& b = b_;','void f(const Cd& a, const Cd& b_, const In& i_, PC& o) { const Cd& b = b_; const In& i = i_;','void f(const Cd& a_, const Cd& b, const In& i, PC& o) { const Cd& a = a_;']
c1=re.search(r'fn\(c, b, i, &f\)',s).group(0)
c2=re.search(r'\(c, b, i, &o\)',s).group(0)
R('00dcd02c',[(H,hs),(c1,['fn(*(const Cd*)&c, b, i, &f)','{ const In& i3 = i; fn(c, b, i3, &f); }','{ const Cd& b3 = b; fn(c, b3, i, &f); }']),(c2,['(c, *&b, *&i, &o)','(c, b, i, (void*)&o)']),
 ('typedef void (*Fp)(const Cd& a, const Cd& b, const In& i, void* o)',['typedef void (*Fp)(const Cd& a, const Cd& b, const In& i, BC& o)'] if 0 else ['typedef void (*Fp)(const Cd& a, const Cd& b, const In& i, void* o)'])])
