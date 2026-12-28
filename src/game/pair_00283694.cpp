#include "wkc2.h"
struct O { char p[64]; void* m; }; struct K { char p[1096]; int v[4]; }; struct G { char b[8]; }; extern "C" { void fn_00bc6180(G*, u32); int fn_00bc61f0(G*); int fn_00bc60e0(G*); int fn_00bc60f0(G*, int); int fn_00bc62a0(G*, int); } extern "C" static O* __attribute__((noinline)) stub_00282d60(G* p0) { O* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static K* __attribute__((noinline)) stub_00280248(void* p0, int p1) { K* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" int fn_00283694(u32 l) { G g[1]; fn_00bc6180(g, l); O* o = stub_00282d60(g); if (!o || fn_00bc60e0(g) <= 2) return fn_00bc61f0(g); int i = fn_00bc60f0(g, 1); K* k = stub_00280248(o->m, i); if (!k) return fn_00bc61f0(g); return fn_00bc62a0(g, k->v[fn_00bc60f0(g, 2)]); }
}
