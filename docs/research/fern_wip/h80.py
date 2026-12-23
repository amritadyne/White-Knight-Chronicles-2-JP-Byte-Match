from h79 import *
T={}
for ob,od,ct in itertools.product(('struct K { u8 v; u8 p[7]; };','struct K { u32 v; };','struct K { u64 v; };','struct K { u8 v; } __attribute__((aligned(8)));','struct K { u32 v; u32 w; };'),(0,1),('u8',)):
   rt='int'; dec=('K d; K c;' if od else 'K c; K d;')+' stub_0003a028(&c, a->k); stub_0003a124(&d, 5);'
   st='static __attribute__((noinline)) void stub_0003a028(K* k, u8 v) { __asm__ volatile ("" : : "r"(k), "r"(v)); }\nstatic __attribute__((noinline)) void stub_0003a124(K* k, int v) { __asm__ volatile ("" : : "r"(k), "r"(v)); }\nstatic __attribute__((noinline)) '+rt+' stub_0003ac68(const K* k, const K* q) { '+rt+' r; __asm__ volatile ("" : "=r"(r) : "r"(k), "r"(q)); return r; }\n'+''.join(f'static __attribute__((noinline)) void {n}(A* a, void* b) {{ __asm__ volatile ("" : : "r"(a), "r"(b)); }}\n' for n in L)
   sw='switch (('+ct+')stub_0003ac68(&c, &d)) { '+' '.join(f'case {i}: {n}(a, b); break;' for i,n in enumerate(L))+' }'
   T[ob[11:22]+str(len(ob))+str(od)]=W+E+ob+'\nstruct A { u8 k; };\n'+st+'void fn_0003aee0(A* a, void* b) { '+dec+' '+sw+' }\n}\n'
sv(0x3aee0,T,4)
