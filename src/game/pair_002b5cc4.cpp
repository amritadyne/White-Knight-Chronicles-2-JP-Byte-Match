#include "wkc2.h"
#include "wkc2.h"
struct Q { int z[2]; u32 a[64]; u32 n; u8 on; }; struct S { char z[368]; Q q; }; extern "C" { const s8* fn_00041bd0(void*); int fn_00bc2f00(const s8*); }
extern "C" int fn_002b5cc4(void* x, void*, S** o) { S* s = *o; const s8* c = fn_00041bd0(x); if (fn_00bc2f00(c) != 4) return -1; s->q.a[s->q.n] = ((c[0] << 24) | (c[1] << 16) | (c[2] << 8) | c[3]); s->q.n++; s->q.on = 1; return 0;}
