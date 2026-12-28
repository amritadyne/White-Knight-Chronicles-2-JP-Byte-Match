import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
b=open(S+'/w55c.cpp').read(); x='_01025f88'
A={'eq':'','plain':('if (eqi(-1, m)) return 0;','if (m == -1) return 0;'),'ne':('if (eqi(-1, m)) return 0;','if (eqi(-1, m)) return ne(m);'),'pne':('if (eqi(-1, m)) return 0;','if (m == -1) return ne(m);'),'ne2':('if (eqi(-1, m)) return 0;','if (eqi(-1, m)) return ner(m);')}
b=b.replace('static bool eqi(','static int ne(int m) { return m != -1 ? m : 0; } static int ner(const int& m) { return m != -1 ? m : !-1; } static bool eqi(')
B={'v':'','r':('static bool putc(E c','static bool putc(E c'),}
P={'and':'','inc':('*this->pninc() = (E)m; return m;','*this->pninc() = toc(m); return m;'),}
b=b.replace('static bool eqi(','static E toc(const int& m) { return (E)m; } static bool eqi(')
C={'E':'','toc':('const E ch = (E)m;','const E ch = toc(m);')}
D={'sep':'','flat':('if (0 < n) ; else if (s.size() < 32) s.appendx(8, 0); else return -1; break;','if (n == 0) { if (s.size() < 32) s.appendx(8, 0); else return -1; } break;'),'ge':('if (0 < n) ; else if (s.size() < 32) s.appendx(8, 0); else return -1; break;','if (0 < n) ; else if (32 <= s.size()) return -1; else s.appendx(8, 0); break;')}
J=[]
for q in itertools.product(A,P,C,D):
  t=b
  for k,d in zip(q,(A,P,C,D)):
    if d[k]: assert d[k][0] in t,(k,d[k]); t=t.replace(*d[k])
  J.append((t,q))
if __name__=='__main__':
  s='_ZN11Fb_01025f88IcE2v4Ei'
  r=run('01025f88',s,J,['-O2']); print([(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in r][:25]); open(S+'/w56.cpp','w').write(J[r[0][2]][0])
