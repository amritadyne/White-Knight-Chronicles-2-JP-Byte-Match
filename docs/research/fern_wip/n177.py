import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00dbce9c'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
i=x.index('struct GL_%s :'%a); j=x.index('Ag_%s* f_'%a); g=x[i:j]; print(g[-200:])
tail='m_12.b = -1.0f; m_12.a = -1.0f;'; assert tail in g
p='const Cd_X& a, const Cd_X& b, const In_X& i, Mg_X* m, Ty t'
for tl in (tail,'m_12.a = -1.0f; m_12.b = -1.0f;'):
 for keep1 in (0,1):
  for base in ('G0_X','GA_X'):
   g1=g.replace('GL_','GM_').replace(tail,'' if not keep1 else tail).replace(': G0_%s {'%a,': %s {'%base.replace('X',a)).replace(': G0_%s(a, b, m)'%a,': %s(a, b, m)'%base.replace('X',a))
   g2=('struct GL_X : GM_X { virtual void q0(); GL_X(%s) : GM_X(a, b, i, m, t) { %s } };\n'%(p,tl if not keep1 else '')).replace('X',a)
   J.append((x[:i]+g1+g2+x[j:],(tl[:6],keep1,base)))
sy='_Z10f_%sRK11Cd_%sS1_RK11In_%sP11Mg_%s'%(a,a,a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00e392c0'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
o='if (ls.getSize() < size) { i -= size - ls.getSize(); size = ls.getSize(); }'; assert o in x
for q in ('if (!(ls.getSize() >= size)) { i -= size - ls.getSize(); size = ls.getSize(); }','if (lt(ls.getSize(), size)) { i -= size - ls.getSize(); size = ls.getSize(); }','const int n = ls.getSize(); if (lt(n, size)) { i -= size - n; size = n; }','if (gt(size, ls.getSize())) { i -= size - ls.getSize(); size = ls.getSize(); }','if ((int)ls.getSize() < (int)size) { i -= size - ls.getSize(); size = ls.getSize(); }','if (ls.m_size < size) { i -= size - ls.m_size; size = ls.m_size; }','{ int n = ls.getSize(); if (n < size) { int d = size - n; i -= d; size = n; } }','if (ls.getSize() - size < 0) { i -= size - ls.getSize(); size = ls.getSize(); }','sync(i, size, ls.getSize());','sync(i, size, ls);','ls.sync(i, size);'):
  h='static inline bool lt(int a, int b) { return a < b; } static inline bool gt(int a, int b) { return a > b; } static inline void sync(int& i, int& size, int n) { if (n < size) { i -= size - n; size = n; } } template <class T> static inline void sync(int& i, int& size, hkArray<T>& ls) { if (ls.getSize() < size) { i -= size - ls.getSize(); size = ls.getSize(); } }\n'
  y=x.replace(o,q).replace('extern "C" void fn_','%sextern "C" void fn_'%h,1).replace('int getSize() const { return m_size; }','int getSize() const { return m_size; } void sync(int& i, int& size) { if (m_size < size) { i -= size - m_size; size = m_size; } }')
  J.append((y,q))
R=run(a,'fn_'+a,J,HF); keep(a,'fn_'+a,'hk3',R,J)
