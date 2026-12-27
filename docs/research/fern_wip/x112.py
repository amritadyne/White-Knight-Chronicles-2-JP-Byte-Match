from alt2 import R
import re,os
S=os.environ['S']
t=open(S+'/keep/hj_00dbd188.cpp').read()
f=re.search(r'\nAg\* f\(.*',t).group(0)
print(f)
H='struct GL : GA { u32 m_116;'
N=[]
base='const Cd& a, const Cd& b, const In& i, Mg* m) { if (!m) return new SB(b, a, i, m); '
for d in ['const Ty t = i.m_64->ge(b, a, i); ','Ty t = i.m_64->ge(b, a, i); ','const int t = i.m_64->ge(b, a, i); ']:
  for s in ['switch (t) { case T1: return new SB(b, a, i, m); case T2: return new GP(a, b, m); case T0: return new GL(a, b, i, m, X); default: return 0; }','switch (t) { case T0: return new GL(a, b, i, m, X); case T2: return new GP(a, b, m); case T1: return new SB(b, a, i, m); default: return 0; }','if (t == T1) return new SB(b, a, i, m); if (t == T2) return new GP(a, b, m); if (t == T0) return new GL(a, b, i, m, X); return 0;','switch (t) { case T0: { Ag* r = new GL(a, b, i, m, X); return r; } case T2: return new GP(a, b, m); case T1: return new SB(b, a, i, m); default: return 0; }']:
    for x in ['(Ty)t','T0']: N.append('\nAg* f('+base+d+s.replace('X',x)+' }')
R('00dbd188',[(H,['struct G0 : GA { virtual void q0(); G0(const Cd& a, const Cd& b, Mg* m) : GA(a, b, m) {} }; struct GL : G0 { u32 m_116;']),('Ty t) : GA(a, b, m)',['Ty t) : G0(a, b, m)']),(f,N)],show=1000)
