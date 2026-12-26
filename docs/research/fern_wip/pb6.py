import pb1
from pb1 import *
F.clear()
MC='''typedef struct { char a[4]; } W4;
#define L1(b) ({ unsigned v_; __asm__ volatile("lwarx %0,%y1" : "=r"(v_) : "Z"(*(b))); v_; })
#define S1(b, v) ({ unsigned r_; __asm__ volatile("stwcx. %2,%y1\\n\\tmfocrf %0,0x80" : "=r"(r_), "=Z"(*(b)) : "r"(v) : "cr0"); r_ & 0x20000000; })
#define L2(b) ({ unsigned v_; __asm__ volatile("lwarx %0,0,%1" : "=r"(v_) : "r"(b)); v_; })
#define S2(b, v) ({ unsigned r_; __asm__ volatile("stwcx. %2,0,%1\\n\\tmfocrf %0,0x80" : "=r"(r_) : "r"(b), "r"(v) : "cr0", "memory"); r_ & 0x20000000; })
static inline bool ca(volatile u32* p, u32 o, u32 n) { u32 r; do { r = L1(p); if (r != o) break; } while (!S1(p, n)); return r == o; }
static inline bool cb(volatile u32* p, u32 o, u32 n) { u32 r; do { r = L2(p); if (r != o) break; } while (!S2(p, n)); return r == o; }
static inline bool cc(u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline bool cd(W4* p, u32 o, u32 n) { u32 r; do { r = L1(p); if (r != o) break; } while (!S1(p, n)); return r == o; }
static inline bool ce(u64 p, u32 o, u32 n) { u32 r; do { r = __lwarx((void*)p); if (r != o) break; } while (!__stwcx((void*)p, n)); return r == o; }
static inline bool cf(u64 p, u32 o, u32 n) { u32 r; do { r = L2(p); if (r != o) break; } while (!S2(p, n)); return r == o; }
#define cC(p, o, n) cc((u32*)(p), o, n)
#define cD(p, o, n) cd((W4*)(p), o, n)
#define cE(p, o, n) ce((u64)(u32)(p), o, n)
#define cF(p, o, n) cf((u64)(u32)(p), o, n)
'''
AL=['ca','cb','cC','cD','cE','cF']
a='00ac8030'; add(a,V(P+AT+M+MC+'extern volatile u32 G __asm__("lbl_0153d208");\n'+X(a,'void* fn_00ab6da8(u32, u32, int)','void fn_00adf308(M*, const char*)','void fn_00adfefc(M*)','void fn_00ab6ca0(void*, u32, int)')+'void f() { if (ld(&G)) return; M* m = (M*)fn_00ab6da8(40, 0x10420000, 3); fn_00adf308(m, "s_mediaListLock"); if (!@0(&G, 0, (u32)m) && m) { fn_00adfefc(m); fn_00ab6ca0(m, 0x10420000, 3); } }',AL))
a='00ac9f48'; add(a,V(P+AT+M+SGd+MC+'struct GG { volatile u32 m, r; }; extern GG G2 __asm__("lbl_0153d238");\n'+X(a,'void fn_00adf080(void*)','void fn_00adfefc(void*)')+'void f() { u32 p; @0 }',['while ((p = ld(&G2.r)) != 0) { if (@1(&G2.r, p, 0)) { fn_00adf080((void*)p); sg.al->v1((void*)p, 0x10340103, 0, 0); } } while ((p = ld(&G2.m)) != 0) { if (@1(&G2.m, p, 0)) { fn_00adfefc((void*)p); sg.al->v1((void*)p, 0x10330103, 0, 0); } }','while ((p = ld(&G2.r)) != 0) { while (!@1(&G2.r, p, 0)) p = ld(&G2.r); fn_00adf080((void*)p); sg.al->v1((void*)p, 0x10340103, 0, 0); } while ((p = ld(&G2.m)) != 0) { while (!@1(&G2.m, p, 0)) p = ld(&G2.m); fn_00adfefc((void*)p); sg.al->v1((void*)p, 0x10330103, 0, 0); }'],AL))
if __name__=='__main__': run(1500)
