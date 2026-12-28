import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
b=open(S+'/w50.cpp').read()
A='if (!(this->gptr() < this->egptr() && this->gptr() == &mc && way == 1 && cvt == 0)) ; else --off;'; assert A in b
J=[(b,'b')]
c1='this->gptr() < this->egptr()'; c2='this->gptr() == &mc'; c3='way == 1'; c4='cvt == 0'
def v(n,s,extra=''): J.append((b.replace(A,s).replace('  void rback()',extra+'  void rback()'),n))
C='%s && %s && %s && %s'%(c1,c2,c3,c4)
v('wb','while (%s) { --off; break; }'%C); v('fb','for (; %s;) { --off; break; }'%C)
v('g1','if (0) { d: --off; } else if (%s) goto d;'%C)
v('g2','goto t; d: --off; goto e; t: if (%s) goto d; e: ;'%C)
v('g3','if (!(%s && %s && %s)) goto e; if (cvt == 0) goto d; goto e; d: --off; e: ;'%(c1,c2,c3))
v('sw','switch (%s) { case 1: --off; }'%C)
v('sw2','if (%s && %s && %s) switch ((int)cvt) { case 0: --off; }'%(c1,c2,c3))
v('sw3','if (%s && %s && cvt == 0) switch (way) { case 1: --off; }'%(c1,c2))
v('ne','if (%s && %s && way == 1) { if (cvt != 0) ; else --off; }'%(c1,c2))
v('ne2','if (%s && %s) { if (way != 1 || cvt != 0) ; else --off; }'%(c1,c2))
v('ne3','if (%s) { if (!(this->gptr() == &mc && way == 1 && cvt == 0)) ; else --off; }'%(c1))
v('inl','adj(off, way);','void adj(int& o, int w) { if (!(%s)) ; else --o; }\n'%C.replace('way','w'))
v('inl2','adj(off, way);','void adj(int& o, int w) { if (%s) --o; }\n'%C.replace('way','w'))
v('inl3','off = adj(off, way);','int adj(int o, int w) { if (%s) return o - 1; return o; }\n'%C.replace('way','w'))
v('inl4','off = adj(off, way);','int adj(int o, int w) { if (%s) return o - 1; else return o; }\n'%C.replace('way','w'))
v('inl5','off = adj(off, way);','int adj(int o, int w) { if (!(%s)) return o; return o - 1; }\n'%C.replace('way','w'))
v('inl6','off = adj(off, way);','int adj(int o, int w) { if (!(%s)) return o; --o; return o; }\n'%C.replace('way','w'))
v('tern','off = !(%s) ? off : off - 1;'%C); v('tern2','off = (%s) ? off - 1 : off;'%C)
v('or','if (this->gptr() >= this->egptr() || this->gptr() != &mc || way != 1 || cvt != 0) ; else --off;')
v('gp','bool k = %s; if (!k) ; else --off;'%C); v('gp2','bool k = !(%s); if (k) ; else --off;'%C)
s='_ZN11Fb_01026c7cIcE7seekoffEiii'
r=run('01026e74',s,J,['-O2']); print([(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in r][:30]); open(S+'/w61.cpp','w').write(J[r[0][2]][0])
