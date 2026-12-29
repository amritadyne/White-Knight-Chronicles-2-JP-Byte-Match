#include "wkc2.h"
struct Fd { char p[2012]; u32 w; }; struct Dst { u32 k0, k4; char s8[64]; char s72[256]; u32 a328, a332, a336, a340, a344, a348, a352, a356, a360, a364, a368, a372, a376, k380;  }; struct Src { u32 k0; u32 z; char s8[96]; char s104[256]; u32 k360, k364, k368, k372, k376, k380, k384, k388, k392, k396, k400, k404, k408; char p[156]; }; struct S { char p[20392]; char k20392[780]; char k21172[44]; Fd k21216; char q[42160 - 23232]; Src k42160; u32 z; };
extern "C" void fn_00bc2ee0(void*, const void*, u32);
extern "C" int fn_0105af08(void*, int);
extern "C" void fn_0105af28(void*);
extern "C" void fn_00bc2f30(void*, int, u32);
extern "C" u32 fn_000f5400(Fd*);
extern "C" void fn_00bc31f0(char*, const char*);
extern "C" int fn_00bc55d0(Dst*, void*);
extern "C" static void __attribute__((noinline)) stub_0011d378(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

struct Hk { char p[43376]; void (*k43376)(Dst*); }; struct Fl { char p[42988]; u32 k; };
static inline bool on(Fd* d) { return (d->w & 4) != 0; } extern "C" int fn_001242c0(S* s, Src* a, int f, int g) { if (a) __builtin_memcpy(&s->k42160, a, 572); if (!f) { Fd* fd = &s->k21216; if (fd->w & 4) { if (!fn_0105af08(s->k20392, 0)) { Dst d; fn_00bc2f30(&d, 0, 384); void (*z)(Dst*) = ((Hk*)s)->k43376; if (z) z(&d); else {  d.a336 = s->k42160.k368; d.a348 = s->k42160.k380; d.a352 = s->k42160.k384; d.a356 = s->k42160.k388; d.k380 = 2; d.a360 = s->k42160.k392; d.a364 = s->k42160.k396; d.a368 = s->k42160.k400; d.a372 = s->k42160.k404; d.a376 = s->k42160.k408; d.a332 = s->k42160.k364; d.a328 = s->k42160.k360; d.a340 = s->k42160.k372; d.a344 = s->k42160.k376; d.k0 = s->k42160.k0; d.k4 = fn_000f5400(fd); fn_00bc31f0(d.s8, s->k42160.s8); fn_00bc2ee0(d.s72, s->k42160.s104, 256); } if (g) d.k380 = 3; stub_0011d378(s); fn_00bc55d0(&d, s->k21172); fn_0105af28(s->k20392); } } ((Fl*)s)->k = 0; } return 1; }
