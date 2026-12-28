import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run; from hv import *
S='/tmp/claude-0/s/551377546439/scratchpad'; a='0104ebb4'; sy='_Z11fn_%sPK11Co_%sPKcS3_'%(a,a)
b=open(S+'/cx_%s.cpp'%a).read(); i=b.index('Bs<E> fn_0104ebb4('); hd=b[:i]
C='lxfrm(s.my(), s.my() + s.size(), f, l, t->h)'
F={'0':'for (c = l - f; 0 < c; ) { s.resize(c); c = %s; if (c <= s.size()) break; }'%C,
'1':'for (c = l - f; 0 < c; ) { s.resize(c); if ((c = %s) <= s.size()) break; }'%C,
'2':'c = l - f; while (0 < c) { s.resize(c); u32 k = %s; c = k; if (k <= s.size()) break; }'%C,
'3':'u32 k; for (c = l - f; 0 < c; c = k) { s.resize(c); k = %s; if (k <= s.size()) { c = k; break; } }'%C,
'4':'for (c = l - f; 0 < c; ) { s.resize(c); c = %s; if (!(s.size() < c)) break; }'%C,
'5':'for (c = l - f; c != 0; ) { s.resize(c); c = %s; if (s.size() >= c) break; }'%C,
'6':'bool g = true; for (c = l - f; g && 0 < c; ) { s.resize(c); c = %s; g = s.size() < c; }'%C,
'7':'c = l - f; if (0 < c) do { s.resize(c); c = %s; } while (s.size() < c && 0 < c);'%C,
'8':'for (c = l - f; 0 < c; ) { s.resize(c); c = %s; if (le(c, s.size())) break; }'%C,
'9':'for (c = l - f; 0 < c; ) { s.resize(c); lx2(&c, s.my(), s.my() + s.size(), f, l, t->h); if (c <= s.size()) break; }',
'a':'for (c = l - f; 0 < c; ) { s.resize(c); c = %s; if (c <= s.size()) goto e; } e:'%C}
R={'0':'void resize(u32 n) { if (n <= m_n) erase(n); else appendi(n - m_n, E()); }'}; assert R['0'] in hd
R['1']='void resize(u32 n) { resize(n, E()); }\n  void resize(u32 n, E c) { if (n <= m_n) erase(n); else appendi(n - m_n, c); }'
R['2']='void resize(u32 n) { if (!(m_n < n)) erase(n); else appendi(n - m_n, E()); }'
R['3']='void resize(u32 n) { if (m_n < n) appendi(n - m_n, E()); else erase(n); }'
R['4']='void resize(const u32& n) { if (n <= m_n) erase(n); else appendi(n - m_n, E()); }'
Z={'0':'size() const { return m_n; }'}
D={'0':'u32 c; Bs<E> s;','1':'Bs<E> s; u32 c;'}
I={'0':'static inline bool le(u32 a, u32 b) { return a <= b; }\nstatic inline void lx2(u32* p, E* f1, E* l1, const E* f2, const E* l2, const u32& h) { *p = lxfrm(f1, l1, f2, l2, h); }\n'}
J=[(hd.replace(R['0'],r)+I['0']+'Bs<E> fn_0104ebb4(const Co_0104ebb4* t, const E* f, const E* l) {\n '+d+'\n '+f+'\n s.resize(c);\n return s;\n}\n',fn+rn+dn) for (fn,f),(rn,r),(dn,d) in itertools.product(F.items(),R.items(),D.items())]
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:200] if z[0]>9000 else J[z[2]][1]) for z in r][:40]); open(S+'/cy_%s.cpp'%a,'w').write(J[r[0][2]][0])
