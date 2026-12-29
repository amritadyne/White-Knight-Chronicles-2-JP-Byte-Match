#include "wkc2.h"
struct Pr { u32 k0; u32 k4; u16 k8, k10; u8 k12, k13, k14; u8 z; u32 k16; u8 k20; char q[11]; Pr() __asm__("fn_00c2e114"); };
struct S { char p[24]; struct M* k24; char q[136224]; char k136252[4]; };
extern "C" static struct I* __attribute__((noinline)) stub_0055e9bc(struct H* p0) { struct I* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" u32 fn_005c5648(char*, int, struct H*);
extern "C" int fn_005762b4(M*, I*);
extern "C" u16 fn_00576298(M*, I*);
extern "C" u32 fn_00577488(M*, I*, u32);
extern "C" u16 fn_0057627c(M*, I*);
extern "C" u32 fn_00576260(M*, I*);
extern "C" u8 fn_00576244(M*, I*);
extern "C" static u8 __attribute__((noinline)) stub_005624fc(S* p0, Pr* p1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" u32 fn_00566b44(S* s, H* h) { M* m = s->k24; I* id = stub_0055e9bc(h); u32 q = fn_005c5648(s->k136252, 3, h); u32 r = q; int n = fn_005762b4(m, id); for (int i = 0; i != n; i++) { Pr p; p.k8 = fn_00576298(m, id); p.k0 = fn_00577488(m, id, i); p.k10 = fn_0057627c(m, id); p.k4 = fn_00576260(m, id); p.k13 = fn_00576244(m, id); if (stub_005624fc(s, &p)) r++; } return r; }
