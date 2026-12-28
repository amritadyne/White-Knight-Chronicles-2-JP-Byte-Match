import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
for a in ('00d173d8','00d174d8'):
  x=open(S+'/x9_%s.cpp'%a).read(); J=[(x,0)]
  for t in ('const Pr_%s* p'%a,'u32 p','const void* p'):
    for th in ('','u32 h = (u32)p; '):
      y=re.sub(r'Mp_%s\(const [^)]*\) __asm__'%a,'Mp_%s(%s) __asm__'%(a,t),x)
      if t[0]=='u': y=y.replace('m_44(p), m_60(p)','m_44((u32)p), m_60((u32)p)')
      J.append((y,t))
  sy='_ZN11BR_%sC1EPK11Pr_%sPKv'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
