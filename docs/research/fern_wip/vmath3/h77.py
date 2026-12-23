from h69 import *
W='#include "wkc2.h"\n'
T={}
ST='struct T { u32 w[11]; %s };\n'
for k,(cls,b) in {'as':('struct T { u32 w[11]; T& operator=(const T& o); }; struct S { T t[40]; };','*a = *b;'),
 'ct':('struct T { u32 w[11]; T(); T(const T& o); }; struct S { T t[40]; };','new (a) S(*b);'),
 'u6':('struct T { u32 w[11]; T& operator=(const T& o); }; struct S { T t[40]; };','for (u64 i = 0; i < 40; i++) a->t[i] = b->t[i];'),
 's6':('struct T { u32 w[11]; T& operator=(const T& o); }; struct S { T t[40]; };','for (s64 i = 0; i != 40; i++) a->t[i] = b->t[i];')}.items():
  T[k]=W+cls+'\ninline void* operator new(__SIZE_TYPE__, void* p) { return p; }\nextern "C" void fn_00595550(S* a, const S* b) { '+b+' }\n'
r=E3(0x595550,T)
for x in sorted(r): print(x[0],x[1],x[2] if x[0]>1e8 else '')
R=sorted(r); open('build/try/ke/00595550.cpp','w').write(T[R[0][1]])
