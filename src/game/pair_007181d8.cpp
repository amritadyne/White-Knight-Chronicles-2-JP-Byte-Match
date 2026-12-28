#include "wkc2.h"
extern "C" { void fn_00bc2ee0(void*, const void*, u32); const char* fn_000785ec(const char*, u32*); u32 fn_00bc2f00(const char*); }
extern "C" {
extern "C" void fn_007181d8(void* z, char* d, const char* s) { const char* s0 = s; u32 n = 0; for (;;) { u32 l = 0; const char* p = fn_000785ec(s, &l); if (!p) break; u32 k = p - s; fn_00bc2ee0(d + n, s, k); n += k; d[n] = 10; n++; s = p + l; } fn_00bc2ee0(d + n, s, fn_00bc2f00(s0) - n); }
}
