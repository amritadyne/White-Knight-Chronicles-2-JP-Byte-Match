import pb1,pa9
from pb1 import *
F.clear()
MC='''#define CASB(G, o, n) ({ bool b_ = false; do { if (__lwarx(&G) != (o)) goto @L; } while (!__stwcx(&G, n)); b_ = true; @L: b_; })
#define CAS(G, o, n) ({ u32 r_; do { r_ = __lwarx(&G); if (r_ != (o)) break; } while (!__stwcx(&G, n)); r_ == (o); })
#define CASR(G, o, n) ({ u32 r_; do { r_ = __lwarx(&G); if (r_ != (o)) break; } while (!__stwcx(&G, n)); r_; })
#define LD(G) ({ u32 v_ = G; __isync(); v_; })
template <u32* G> struct Dummy;
template <volatile u32& G> static inline bool tcas(u32 o, u32 n) { u32 r; do { r = __lwarx(&G); if (r != o) break; } while (!__stwcx(&G, n)); return r == o; }
template <volatile u32& G> static inline u32 tld() { u32 v = G; __isync(); return v; }
'''.replace('goto @L','break').replace(' @L: b_;',' b_;').replace('b_ = true;','b_ = true;')
a='00ac8030'; add(a,V(P+AT+M+MC+'@2\n'+X(a,'void* fn_00ab6da8(u32, u32, int)','void fn_00adf308(M*, const char*)','void fn_00adfefc(M*)','void fn_00ab6ca0(void*, u32, int)')+'void f() { if (@1) return; M* m = (M*)fn_00ab6da8(40, 0x10420000, 3); fn_00adf308(m, "s_mediaListLock"); if (@0 && m) { fn_00adfefc(m); fn_00ab6ca0(m, 0x10420000, 3); } }',['!CAS(G, 0, (u32)m)','CASR(G, 0, (u32)m) != 0','!tcas<G>(0, (u32)m)','!cas(&G, 0, (u32)m)'],['LD(G)','ld(&G)','tld<G>()'],['extern volatile u32 G __asm__("lbl_0153d208");','volatile u32 G;']))
a='00ac9f48'; add(a,V(P+AT+M+SGd+MC+'extern volatile u32 G0 __asm__("lbl_0153d238"); extern volatile u32 G1 __asm__("lbl_0153d23c");\nstruct GG { volatile u32 m, r; }; extern GG G2 __asm__("lbl_0153d238");\n'+X(a,'void fn_00adf080(void*)','void fn_00adfefc(void*)')+'void f() { u32 p; @0 }',['while ((p = ld(&G2.r)) != 0) { if (@1(@2, p, 0)) { fn_00adf080((void*)p); sg.al->v1((void*)p, 0x10340103, 0, 0); } } while ((p = ld(&G2.m)) != 0) { if (@1(@3, p, 0)) { fn_00adfefc((void*)p); sg.al->v1((void*)p, 0x10330103, 0, 0); } }','while ((p = ld(&G2.r)) != 0) { while (!@1(@2, p, 0)) p = ld(&G2.r); fn_00adf080((void*)p); sg.al->v1((void*)p, 0x10340103, 0, 0); } while ((p = ld(&G2.m)) != 0) { while (!@1(@3, p, 0)) p = ld(&G2.m); fn_00adfefc((void*)p); sg.al->v1((void*)p, 0x10330103, 0, 0); }'],['CAS','p == CASR'],['G1','G2.r'],['G0','G2.m']))
if __name__=='__main__': run(1500)
