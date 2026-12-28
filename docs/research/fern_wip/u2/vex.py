import sys;sys.argv=['x','1','1']
import bat; from swd import *; import os; from multiprocessing.pool import ThreadPool; S=os.environ['S']
A='00c31f48';s=open(S+'/va_00c31f48_arr.cpp').read(); C='  Bs(const Bs& s) { T::tidy(this, false, 0); assign(s, 0, (u32)-1); }'; assert C in s
CC=[C,'  Bs(const Bs& s) { tidyo(false, 0); assign(s, 0, (u32)-1); }']+['  Bs(const Bs& s) %s'%x for x in ('{ T::tidy(this, false, 0); assign(s, 0, (u32)-1); }','{ T::tidy(this, false, 0); this->assign(s, 0, (u32)-1); }','{ Bs* t = this; T::tidy(t, false, 0); t->assign(s, 0, (u32)-1); }','{ tidyo(false, 0); *this = s; }','{ tidyo(); assign(s); }','{ tidyo(); assign(s, 0, (u32)-1); }',': T() { tidyo(false, 0); assign(s, 0, (u32)-1); }','{ tidyo(false, 0); assignq(s, 0, (u32)-1); }','{ T::tidy(this, false, 0); assignq(s, 0, (u32)-1); }','{ void* t = this; T::tidy((Bs*)t, false, 0); ((Bs*)t)->assign(s, 0, (u32)-1); }','{ u32 t = (u32)this; T::tidy((Bs*)t, false, 0); ((Bs*)t)->assign(s, 0, (u32)-1); }')]
EXT='  void tidyo() { T::tidy(this, false, 0); }\n  Bs& assign(const Bs& s) { return assign(s, 0, (u32)-1); }\n  Bs& assignq(const Bs& s, u32 o, u32 n) { return assign(s, o, n); }\n'
EXL=[('explicit logic_error(const Ss& m) : _Str(m) {}','explicit logic_error(const Ss& m) : _Str(m) {}'),('explicit logic_error(const Ss& m) : _Str(m) {}','explicit logic_error(const Ss& m) : exception(), _Str(m) {}'),('virtual ~logic_error() throw();','virtual ~logic_error() throw() {}')]
T=bat.target(A);V=[]
for i,c in enumerate(CC):
    for j,(a,b) in enumerate(EXL): V.append((i,j,s.replace(C,c+'\n'+EXT).replace(a,b)))
def f(t):
    k,(i,j,z)=t; r=compf('8insert_nE',k,z,['-O2']); return (bat.sc(T,r[1]) if r!='x' else 9999,i,j,z)
R=sorted(ThreadPool(2).map(f,list(enumerate(V)))); print([x[:3] for x in R]); print(ERR[:1]); open(S+'/vex.cpp','w').write(R[0][3])
