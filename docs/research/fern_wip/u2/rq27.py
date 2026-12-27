import os,itertools
S=os.environ['S']
from rp1 import *
z=open(S+'/keep/zz_00b112d0.cpp').read(); i=z.index('struct Op {'); H=z[:i].replace('S& fn_00c6c998(S&, u32);','').replace('__asm__(".text\\n");\n','')
H+='struct Tx { int z[3]; const char* nm; }; struct Ar { u32 cap, n; Tx** d; Tx*& operator[](u32 i) { return d[i]; } }; struct T { int z[3]; const char* nm; Ar a; };\n'
V=[]
for sg in ('T* t',):
 for a in ('Ar& a = ((T*)t)->a;','Ar* p = &((T*)t)->a; Ar& a = *p;'):
  for l in ('for (u32 i = 0; i < a.n; i++) { Tx* x = a[i]; ind(n); fn_00c6b7a8(fn_00c61740(fn_00c61740(cout_, s4), x->nm)); }','for (u32 i = 0; i != a.n; i++) { Tx* x = a[i]; ind(n); fn_00c6b7a8(fn_00c61740(fn_00c61740(cout_, s4), x->nm)); }','for (u32 i = 0; i < a.n; i++) { Tx* x = a.d[i]; ind(n); fn_00c61740(cout_, s4); fn_00c6b7a8(fn_00c61740(cout_, x->nm)); }','for (u32 i = 0; i < a.n; i++) { pr(a[i], n); }'):
   V.append(H+'static inline void pr(Tx* x, int n) { ind(n); fn_00c6b7a8(fn_00c61740(fn_00c61740(cout_, s4), x->nm)); }\nextern "C" void fn(T* t, int n) { ind(n); fn_00c6b7a8(fn_00c61740(fn_00c61740(cout_, s1), t->nm)); ind(n); fn_00c6b7a8(fn_00c61740(cout_, s3)); n++; %s %s n--; ind(n); fn_00c6b7a8(fn_00c61740(cout_, s5)); }\n// as .fn 00b0e06c\n'%(a,l))
go('00b0e06c',V)
