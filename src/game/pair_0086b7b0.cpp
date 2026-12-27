#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[240]; void* h; };
extern "C" { u16 fn_00bc9a10(void*); void* fn_00bc9a20(void*, u16); u8 fn_00bc9a30(void*); }
extern "C" void* fn_0086b7b0(u16 k, S* s) { void* h = s->h; u16 n = 0; for (u16 i = 0; i < fn_00bc9a10(h); i++) { void* p = fn_00bc9a20(h, i); if (fn_00bc9a30(p)) { if (n == k) return p; n++; } } return 0; }
