import os,re,itertools; S=os.environ['S']; from kp import *
OP=[['GS_LIB','GS_GROW grow','GS_AI inline __attribute__((always_inline))','GS_TIDY_DTOR'],[],['GS_LIB'],['GS_LIB','GS_TIDY_DTOR'],['GS_LIB','GS_GROW grow'],['GS_LIB','GS_GROW grow','GS_TIDY_DTOR'],['GS_LIB','GS_AI inline __attribute__((always_inline))'],['GS_LIB','GS_GROW grow','GS_AI inline __attribute__((always_inline))']]
B='''#include "wkc2_gstring.h"
struct Fl_X : std::runtime_error { explicit Fl_X(const Ss& m) : std::runtime_error(m) {} virtual ~Fl_X() throw(); };
struct Ib_X { void* v; u32 sd; u32 st, ex; void clear(u32 s, bool r); };
void Ib_X::clear(u32 s, bool r) { @ }
'''
T=lambda c:'throw Fl_X("ios_base::%s set");'%c
TI=lambda c:'throw Fl_X(Ss("ios_base::%s set", Ss::Gri()));'%c
F=['st = s & 23; if ((st & ex) == 0) ; else if (r) throw; else if (st & ex & 4) %s else if (st & ex & 2) %s else %s'%(TI('badbit'),T('failbit'),T('eofbit')),
'st = s & 23; u32 e = st & ex; if (e == 0) return; if (r) throw; if (e & 4) %s if (e & 2) %s %s'%(TI('badbit'),T('failbit'),T('eofbit'))]
J=[(''.join('#define %s\n'%x for x in o)+B.replace('@',f).replace('_X','_00bae3b8'),(i,j)) for i,o in enumerate(OP) for j,f in enumerate(F)]
R=run('00bae3b8','_ZN11Ib_00bae3b85clearEjb',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R]); open(S+'/w16.cpp','w').write(J[R[0][2]][0])
