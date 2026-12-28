import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n916 import *
SYD='  Bs<E> sy;\n  if (io.flags() & 8) sy = p->cs();\n'
SY={
'a':'  Bs<E> sy; sy.m_n = 0;\n  if (io.flags() & 8) sy = p->cs();\n',
'b':'  Bs<E> sy;\n  if ((io.flags() & 8) == 0) ; else sy = p->cs();\n',
'c':'  Bs<E> sy;\n  if (0 != (8 & io.flags())) sy = p->cs();\n',
'd':'  Bs<E> sy;\n  if (io.flags() & 8) { sy = p->cs(); }\n',
'e':'  Bs<E> sy; const u32 f8 = io.flags();\n  if (f8 & 8) sy = p->cs();\n',
'f':'  Bs<E> sy; { Bs<E>& t_ = sy; if (io.flags() & 8) t_ = p->cs(); }\n',
'g':'  Bs<E> sy; if (io.fl & 8) sy = p->cs();\n',
'h':'  const u32 f8 = io.flags(); Bs<E> sy;\n  if (f8 & 8) sy = p->cs();\n',
'i':'  const bool f8 = (io.flags() & 8) != 0; Bs<E> sy;\n  if (f8) sy = p->cs();\n',
'j':'  Bs<E> sy; sy.u.b[0] = 0;\n  if (io.flags() & 8) sy = p->cs();\n',
'k':'  Bs<E> sy; sy.eos(0);\n  if (io.flags() & 8) sy = p->cs();\n',
'l':'  Bs<E> sy; sy.tidy();\n  if (io.flags() & 8) sy = p->cs();\n',
'm':'  Bs<E> sy; sy.m_r = 15;\n  if (io.flags() & 8) sy = p->cs();\n',
}
if __name__=='__main__':
  J=[(tr(rp((SYD,SY[k]))),k) for k in SY]
  for o in ('E(0)','(E)0','(E)\'\\0\''): J.append((b3().replace('#include "wkc2_xstring.h"','#include "wkc2_xstring.h"\n//'+o),o))
  grp(ev(J,top=2,out='w_17'))
