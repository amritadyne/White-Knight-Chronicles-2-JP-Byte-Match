import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00e51ef4'; x=open(S+'/x9_%s.cpp'%a).read().replace('float m_32, m_36; u32 zz[1];','u32 zz[3]; float m_32, m_36;').replace('TtSetStaticFric','TtSetSoftContact'); J=[]
for st in ('m_0 = 23; m_16 = 48; m_32 = a; m_36 = b;','m_0 = 23; m_16 = 48; m_36 = b; m_32 = a;'):
 for sz in ('','u32 ze[2]; '):
  for al in ('return *r; }','return *r; } '):
   for mk in ('new Cm_%s(x, y)'%a,'mk_%s(x, y)'%a):
    y=x.replace('m_0 = 23; m_16 = 48; m_32 = a; m_36 = b;',st).replace('u32 zz[3]; float m_32, m_36;','u32 zz[3]; float m_32, m_36; '+sz)
    if mk[0]=='m': y=y.replace('new Cm_%s(x, y)'%a,mk).replace('extern "C" Cm_%s* fn_00e3b2f0'%a,'static inline Cm_%s* mk_%s(float a, float b) { Cm_%s* p = new Cm_%s(a, b); return p; }\nextern "C" Cm_%s* fn_00e3b2f0'%((a,)*5))
    J.append((y,(st,sz,mk)))
sy='_Z10f_%sP11Mg_%sffP11Co_%s'%(a,a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
