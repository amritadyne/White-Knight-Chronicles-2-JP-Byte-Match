import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
b=open(S+'/w50.cpp').read(); X='_01026c7c'
A='if (!(this->gptr() < this->egptr() && this->gptr() == &mc && way == 1 && cvt == 0)) ; else --off;'; assert A in b
J=[(b,'b')]
c1='this->gptr() < this->egptr()'; c2='this->gptr() == &mc'; c3='way == 1'; c4='cvt == 0'
def v(n,s,extra=''): J.append((b.replace(A,s).replace('  void rback()',extra+'  void rback()'),n))
dec=['--off;','off -= (int)sizeof(E);','off = off - 1;','off += -1;']
for i,d in enumerate(dec):
  v('n%d'%i,'if (%s && %s && %s && %s) %s'%(c1,c2,c3,c4,d))
  v('g%d'%i,'if (gb()) if (%s && %s) %s'%(c3,c4,d),'bool gb() const { return this->gptr() != 0 && this->gptr() < this->egptr() ? this->gptr() == &mc : false; }\n')
  v('h%d'%i,'if (gb() && %s && %s) %s'%(c3,c4,d),'bool gb() const { return this->gptr() < this->egptr() && this->gptr() == &mc; }\n')
  v('i%d'%i,'if (gb(way)) %s'%(d),'bool gb(int way) const { return this->gptr() < this->egptr() && this->gptr() == &mc && way == 1 && cvt == 0; }\n')
  v('j%d'%i,'if (gb(way)) %s'%(d),'bool gb(int way) const { if (this->gptr() < this->egptr() && this->gptr() == &mc && way == 1 && cvt == 0) return true; return false; }\n')
  v('k%d'%i,'off -= gb(way) ? 1 : 0;','bool gb(int way) const { return this->gptr() < this->egptr() && this->gptr() == &mc && way == 1 && cvt == 0; }\n')
  v('l%d'%i,'if (%s && %s && %s && %s) { %s if (off == 0) ; }'%(c1,c2,c3,c4,d))
  v('m%d'%i,'if (%s && %s && %s) { if (cvt == 0) %s else ; }'%(c1,c2,c3,d))
  v('o%d'%i,'if (%s && %s && %s && %s) for (int i = 0; i < 1; ++i) %s'%(c1,c2,c3,c4,d))
  v('p%d'%i,'if (%s && %s && %s && %s) do { %s } while (0);'%(c1,c2,c3,c4,d))
  v('q%d'%i,'if (%s && %s && %s && %s) { %s for (int i = 0; i < 2; ++i) ; }'%(c1,c2,c3,c4,d))
  v('r%d'%i,'if (%s && %s && %s && %s) { for (int i = 0; i < 2; ++i) ; %s }'%(c1,c2,c3,c4,d))
s='_ZN11Fb_01026c7cIcE7seekoffEiii'
r=run('01026e74',s,J,['-O2']); print([(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in r][:30]); open(S+'/w61.cpp','w').write(J[r[0][2]][0])
