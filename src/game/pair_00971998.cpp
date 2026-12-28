#include "wkc2.h"
struct B { u32 z[2]; u32 k; }; struct S1 { u32 a, b; }; struct S { char p[80]; S1 q; char r[44]; B* b; }; inline bool nz(const S1& q) { return q.a || q.b; }
extern "C" {
extern "C" u32 fn_00971998(void*, S* s) { if (!s) return 0; u32 r = (s->b && (*(void**)&s->b->k)) ? 0xf0000 : 0; if (nz(s->q)) r |= 0x100000; return r; }
}
