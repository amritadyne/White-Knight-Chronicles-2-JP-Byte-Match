from h69 import *
W='#include "wkc2.h"\n'; E='extern "C" {\n'
T={}
for n,(a,N) in {'de4':(0x595de4,10)}.items():
  for tk,ty in {'a':'struct R { u32 w[%d]; };'%N,'o':'struct R { u32 w[%d]; inline R() {} inline R(const R& o) { __builtin_memcpy(this, &o, sizeof(*this)); } inline R& operator=(const R& o) { __builtin_memcpy(this, &o, sizeof(*this)); return *this; } };'%N,'l':'struct R { u32 w[%d]; inline R() {} inline R(const R& o) { for (int i = 0; i < %d; i++) w[i] = o.w[i]; } inline R& operator=(const R& o) { for (int i = 0; i < %d; i++) w[i] = o.w[i]; return *this; } };'%(N,N,N)}.items():
    for i,b in enumerate(['*a = stub_005947b4(a);','R r = stub_005947b4(a); *a = r;','R r = stub_005947b4(a); for (int i = 0; i < 10; i++) a->w[i] = r.w[i];','R r = stub_005947b4(a); __builtin_memcpy(a, &r, sizeof(r));','R r; stub_b(&r, a); *a = r;','R r; stub_b(&r, a); for (int i = 0; i < 10; i++) a->w[i] = r.w[i];']):
     for rt,x in (('void',''),('R&',' return *a;'),('R*',' return a;')):
      T[tk+str(i)+rt]=W+E+ty+'\nstatic R __attribute__((noinline)) stub_005947b4(void* a) { R r; __asm__ volatile ("" : "=m"(r) : "r"(a)); return r; }\nstatic void __attribute__((noinline)) stub_b(R* r, void* a) { __asm__ volatile ("" : : "r"(r), "r"(a)); }\n'+rt+' fn_00595de4(R* a) { '+b+x+' }\n}\n'
sv(0x595de4,T,5)
