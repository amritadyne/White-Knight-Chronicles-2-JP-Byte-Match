import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *; import trc
b=open(S+'/w51.cpp').read(); J=[]
def v(n,*ab):
  t=b
  for u,w in ab: assert u in t,(n,u); t=t.replace(u,w)
  J.append((t,n))
v('b')
v('eq',('if (-1 == this->v4()) return false;','if (eqi(-1, this->v4())) return false;'),('bool endw();','static bool eqi(const int& a, const int& b) { return a == b; } bool endw();'))
v('nest',('if (cvt == 0 || !wr) return true;','if (cvt != 0 && wr) {'),('return false; } } }\n','return false; } } } return true; }\n'))
v('c2',('case 3: return true;','case 3: return true; case 2: return false;'))
v('c2b',('case 3: return true;','case 2: return false; case 3: return true;'))
v('n1',('if (0 < n && n != fn_00b90a28(&*s.my(), 1, n, fi)) return false;','if (0 < n) { if (n != fn_00b90a28(&*s.my(), 1, n, fi)) return false; }'))
v('n2',('if (!wr) return true;','if (wr == false) return true;'))
v('ret',('if (0 < n && n != fn_00b90a28(&*s.my(), 1, n, fi)) return false;','bool ok = n == 0 || n == fn_00b90a28(&*s.my(), 1, n, fi); if (!ok) return false;'))
v('len',('n != fn_00b90a28(&*s.my(), 1, n, fi)','fn_00b90a28(&*s.my(), 1, n, fi) != n'))
v('exp',('if (0 < n &&','if (__builtin_expect(0 < n, 0) &&'))
v('expw',('if (!wr) return true;','if (__builtin_expect(!wr, 1)) return true;'))
v('expo',('if (-1 == this->v4()) return false;','if (__builtin_expect(-1 == this->v4(), 1)) return false;'))
v('expc',('if (cvt == 0 || !wr) return true;','if (__builtin_expect(cvt == 0 || !wr, 1)) return true;'))
v('expz',('if (n == 0) s','if (__builtin_expect(n == 0, 0)) s'))
s='_ZN11Fb_010264c0IcE4endwEv'
if __name__=='__main__':
  r=run('010264c0',s,J,['-O2']); print([(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in r])
  for t,n in J[:1]+[q for q in J if q[1] in('expc','exp')]:
    print(n); print(' | '.join(re.sub(r' +',' ',z) for z in trc.fr(77,t,['-O2'],'endw'))[:900])
