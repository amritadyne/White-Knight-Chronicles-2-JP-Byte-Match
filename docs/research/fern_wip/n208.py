import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *; import lh
O=['-O2']
a='00bb1e78'; J=[]
B='\nstruct Fc_X { virtual ~Fc_X() {} u32 m_r; Fc_X(u32 r = 0) : m_r(r) {} };\nstruct Li_X : Fc_X { void** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_X(bool x); virtual ~Li_X(); };\nLi_X::Li_X(bool x) : Fc_X(1), m_v(0), m_n(0), m_c(0), m_x(x), m_nm("*") {}\n'.replace('_X','_'+a)
for ai in (0,1): J.append((lh.H('grow',ai)+B,ai))
sy='_ZN11Li_%sC1Eb'%a; R=run(a,sy,J,O); keep(a,sy,'u2',R,J)
for a,m,t,e in (('00bb34e4','xlen','string too long','length_error'),('00bb392c','xran','invalid string position','out_of_range')):
  J=[]
  for ai in (0,1):
    for f in ('void Xb::%s() { throw std::%s("%s"); }'%(m,e,t),'void Xb::%s() { throw std::%s(Ss("%s")); }'%(m,e,t)):
      J.append((lh.H('growi',ai)+'\n'+f+'\n',(ai,f)))
  sy='fn_'+a; R=run(a,sy,J,O); keep(a,sy,'u2',R,J)
