#include "wkc2.h"
struct Q { u32 a, b; u32 y[4]; int k; }; struct O { char p[3856]; Q q; }; struct G { char b[8]; }; extern "C" { void fn_00bc6180(G*, u32); int fn_00bc61f0(G*); int fn_00bc60e0(G*); u32 fn_00bc60f0(G*, int); int fn_00bc6190(G*); } extern "C" static O* __attribute__((noinline)) stub_00282d60(G* p0) { O* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_00285920(u32 l) { G g[1];  fn_00bc6180(g, l); O* o = stub_00282d60(g); if (!o || fn_00bc60e0(g) <= 1) return fn_00bc61f0(g); u32 a = fn_00bc60f0(g, 1); u32 b = fn_00bc60f0(g, 2); Q* q = &o->q; q->b = a; q->k = -1; q->a = b; return fn_00bc6190(g);  }
}
