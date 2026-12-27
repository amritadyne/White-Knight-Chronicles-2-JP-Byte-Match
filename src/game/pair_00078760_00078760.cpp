#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
int __attribute__((noinline)) stub_00077ff4(const char* a, int* b) { g_any++; return g_any; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
extern "C" int fn_00078760(const char* s) { u16 n = 0; const char* p = s; if (s) while (*p) { int l = 0; int c = stub_00077ff4(p, &l); if (c == '\n') { n++; p += l; } else if (c == '\r') { int m = 0; int d = stub_00077ff4(p + l, &m); if (d == '\n') { n++; p += l + m; } else { if (d == 0) break; n++; p += l; } } else { if (c == '\\') { int m = 0; int d = stub_00077ff4(p + l, &m); if (d == 'n') { n++; p += l + m; continue; } if (d == 0) break; } p += l; } } return n; }
