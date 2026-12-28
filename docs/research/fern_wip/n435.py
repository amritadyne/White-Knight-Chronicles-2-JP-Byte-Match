import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n434 import *
b=[t for t,n in J if n=='eq'][0]; open(S+'/w52.cpp','w').write(b)
J=[]
def v(n,*ab):
  t=b
  for u,w in ab: assert u in t,(n,u); t=t.replace(u,w)
  J.append((t,n))
v('b'); v('n1',('if (0 < n && n != fn_00b90a28(&*s.my(), 1, n, fi)) return false;','if (0 < n) { if (n != fn_00b90a28(&*s.my(), 1, n, fi)) return false; }'))
v('len',('n != fn_00b90a28(&*s.my(), 1, n, fi)','fn_00b90a28(&*s.my(), 1, n, fi) != n'))
v('dc',(' d; switch',' d; switch')); v('cnt',('u32 n = d - &*s.my();','u32 n = (u32)(d - &*s.my());'))
v('eof',('eqi(-1, this->v4())','eqi(Tq_eof(), this->v4())'),('template <class E> struct Sb','static inline int Tq_eof() { return -1; }\ntemplate <class E> struct Sb'))
s='_ZN11Fb_010264c0IcE4endwEv'
r=run('010264c0',s,J,['-O2']); print([(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in r])
