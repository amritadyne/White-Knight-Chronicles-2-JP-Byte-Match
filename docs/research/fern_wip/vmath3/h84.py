from h69 import *
W='#include "wkc2.h"\n'; E='extern "C" {\n'
T={}
S0='static R __attribute__((noinline)) stub_005947b4(void* a) { R r; __asm__ volatile ("" : "=m"(r) : "r"(a)); return r; }\nstatic void __attribute__((noinline)) stub_b(void* r, void* a) { __asm__ volatile ("" : : "r"(r), "r"(a)); }\n'
flds=' '.join(f'u32 f_{4*i:x};' for i in range(10))
for tk,ty in {'a':'struct R { u32 w[10]; };','f':'struct R { '+flds+' };'}.items():
  for i,b in enumerate(['R r = stub_005947b4(a); __builtin_memcpy(a, &r, 40);','R r = stub_005947b4(a); __builtin_memcpy((u32*)(char*)a, (u32*)(char*)&r, 40);','R r; stub_b(&r, a); __builtin_memcpy(a, &r, 40);','R r; stub_b((void*)((&r)), (void*)(a)); __builtin_memcpy((u32*)(char*)a, (u32*)(char*)&r, 40);','R r; stub_b((void*)((&r)), (void*)(a)); __builtin_memcpy((u32*)a, (u32*)&r, 40);','R r = stub_005947b4(a); __builtin_memcpy((u32*)a, (u32*)&r, 40);']):
    T[tk+str(i)]=W+E+ty+'\n'+S0+'void fn_00595de4(R* a) { '+b+' }\n}\n'
for x in sorted(E3(0x595de4,T)): print(x)
