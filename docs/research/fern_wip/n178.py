import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00dbce9c'; x=open(S+'/x9_%s.cpp'%a).read(); J=[(x,'0')]
p='const Cd_X& a, const Cd_X& b, const In_X& i, Mg_X* m, Ty t'
i=x.index('struct GL_%s :'%a); lvl=('struct GN_X : GM_X { virtual void q0(); GN_X(%s) : GM_X(a, b, i, m, t) {} };\n'%p)
lv2=('struct GO_X : GN_X { virtual void q0(); GO_X(%s) : GN_X(a, b, i, m, t) {} };\n'%p)
for L,last in (('','GM_X'),(lvl,'GN_X'),(lvl+lv2,'GO_X')):
 for o in ('m_116 = i.m_0; m_120 = true; m_121 = t;','m_120 = true; m_121 = t; m_116 = i.m_0;','m_121 = t; m_120 = true; m_116 = i.m_0;','m_121 = t; m_116 = i.m_0; m_120 = true;','m_120 = true; m_116 = i.m_0; m_121 = t;'):
  for ml in (0,1):
   y=x[:i]+L.replace('X',a)+x[i:].replace(': GM_%s'%a,': '+last.replace('X',a))
   y=y.replace('m_116 = i.m_0; m_120 = true; m_121 = t;',o)
   if ml: y=re.sub(r'G0_%s\(a, b, m\) \{ [^;]*; [^;]*; [^;]*;'%a,'G0_%s(a, b, m), %s {'%(a,', '.join(re.sub(r'(\w+) = (.*)',r'\1(\2)',q.strip()) for q in o.split(';') if q.strip())),y)
   J.append((y,(last,o,ml)))
sy='_Z10f_%sRK11Cd_%sS1_RK11In_%sP11Mg_%s'%(a,a,a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
