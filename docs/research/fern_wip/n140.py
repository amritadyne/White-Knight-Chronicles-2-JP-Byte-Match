import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00c49e20'; J=[]
for md in range(6):
  A='struct Q { ~Q() __asm__("fn_0096a7cc"); u32 z[276]; }; struct Q2 { ~Q2() __asm__("fn_0096a7cc"); u32 z[90]; };'
  A='struct Q { ~Q() __asm__("fn_0096a7cc"); u32 z[%d]; }; struct Cs { u32 z[%d]; %s };'
  # object: vptr; +8: struct { u32 a[4]; Q(16)...} ; at 1120+8 bccf0 thing, at 1520 bccd00
  inner='struct In { u32 z[4]; Q m_16; char pad[%d]; ~In() {} };'
  J.append(('#include "wkc2.h"\nextern "C" { void fn_00bccd00(void*)%s; void fn_00bcccf0(void*)%s; }\nstruct Q { ~Q() __asm__("fn_0096a7cc"); u32 z[4]; }; struct L { u32 z[98]; ~L() { fn_00bcccf0(this); } };\nstruct In { u32 z[4]; Q m_16; u32 y[%d]; %s}; struct R { virtual ~R() {} static void operator delete(void* p) __asm__("fn_00bc8190"); };\nstruct T_%s { static void operator delete(void* p) __asm__("fn_00bc8190"); In m_8; %s u32 m_1520[4]; virtual ~T_%s(); };\nT_%s::~T_%s() { fn_00bccd00(m_1520); }\n'%(*(('',)*2 if md&1 else (' throw()',)*2),272,['','L l; '][md//2%2] if 0 else 'L l; ',a,'',a,a,a),md))
  h=J[-1][0]
  if md//2==1: J[-1]=(h.replace('In m_8; ','In m_8; ').replace('L l; }; struct R','}; struct R').replace('In m_8;','In m_8; L l;'),md)
  if md//2==2: J[-1]=(h.replace('L l; }; struct R','~In() { fn_00bcccf0((char*)this + 1120); } }; struct R'),md)
sy='_ZN10T_%sD0Ev'%a; R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
run('00c49ef4','_ZN10T_%sD1Ev'%a,J,['-O2']);
