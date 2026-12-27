#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
u32 __attribute__((noinline)) stub_000897e0(u32 a) { g_any++; return g_any; }
void __attribute__((noinline)) stub_0008948c(void* a, u32* b, u32* c) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
extern "C" u32 fn_000899e4(void* k, const u32* in, u32 len, u32* out, u32 cap) { if (len & 7) return 0; if (stub_000897e0(len) > cap) return 0; int n = len >> 3; for (int i = 0; i < n; i++) { u32 a = in[0]; u32 b = in[1]; stub_0008948c(k, &a, &b); out[0] = a; out[1] = b; in += 2; out += 2; } return n * 8; }
