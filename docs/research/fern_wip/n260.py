import os; S=os.environ['S']; from swd import *
H='#define GS_LIB\n#define GS_GROW grow\n#include "wkc2_gstring.h"\n'
E1='struct A : std::exception { Ss s; explicit A(const Ss& m) : s(m) {} virtual ~A() throw(); virtual const char* what() const throw(); };\n'
V={'plain':'void f() { throw std::runtime_error("bad locale name"); }','arg':'void f(const Ss& q) { throw std::runtime_error(q); }','cond':'void f(int c) { if (c) throw std::runtime_error("bad locale name"); fn_g(); }',
'try':'void f(int c) { try { if (c) throw std::runtime_error("bad locale name"); } catch (...) { fn_g(); throw; } }','loc':'void f(int c) { Ss q("aa"); if (c) throw std::runtime_error("bad locale name"); fn_g(); }'}
for n,v in V.items():
  r=compf('_Z1fv' if n=='plain' else '_Z1fRK2BsIcE' if n=='arg' else '_Z1fi',8000+len(n),H+'extern "C" void fn_g();\n'+v+'\n',['-O2'])
  L=r[1] if r and r!='x' else r
  if not isinstance(L,list): print(n,str(L)[:200]); continue
  i=[k for k,x in enumerate(L) if x.startswith('li r3,32')]; print(n,len(L),' ; '.join(L[i[0]-2:i[0]+28]) if i else L[:5])
