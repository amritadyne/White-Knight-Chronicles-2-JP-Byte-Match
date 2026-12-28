#include "wkc2.h"
struct O { char p[8620]; int m; }; struct RR { char p[28]; char n[10]; u16 h38, h40; }; struct T2 { char p[472]; u16 h; }; struct GF { char p[164]; char* p164; };
extern "C" static RR* __attribute__((noinline)) stub_008f6ef8(O* p0) { RR* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static u32 __attribute__((noinline)) stub_008f5bbc(O* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static u32 __attribute__((noinline)) stub_008f5634(O* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static RR* __attribute__((noinline)) stub_008f621c(O* p0, u32 p1) { RR* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" { extern GF* g_014fae3c; void* fn_00bcb8b0(void*); T2* fn_0093ac1c(void*, char*); u32 fn_00bcb8c0(u32, u16); RR* fn_00bcb850(RR*); }
extern "C" int fn_008fcb84(O* o) { RR* r = stub_008f6ef8(o); int n = 0; if (o->m == 10) { if (stub_008f621c(o, stub_008f5634(o))) { n = 1; r = fn_00bcb850(stub_008f621c(o, stub_008f5634(o))); } } if (r) { u32 k = stub_008f5bbc(o); T2* q = fn_0093ac1c(fn_00bcb8b0(g_014fae3c->p164 + 8), r->n); if (q && n < fn_00bcb8c0(k, q->h)) return r->h40; return r->h38; } return 0; }
