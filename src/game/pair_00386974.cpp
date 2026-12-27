#include "wkc2.h"

#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
void __attribute__((noinline)) stub_0037cbf8(void* a, int b) { g_any++; }
void __attribute__((noinline)) stub_00383d90(void* a, int b) { g_any++; }
void __attribute__((noinline)) stub_00386370(void* a) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct A { char p0[44]; void* f44; char p1[248]; void* f296; char p[84]; char m[3078]; bool f; char q; int n; }; extern "C" { void fn_00499d50(void*); void fn_00419ef0(void*); }
extern "C" int fn_00386974(A* a, int x, bool* o) { *o = 0; switch (a->n) { case 10: stub_0037cbf8(a->m, 1); stub_00383d90(a->m, 3220); stub_00383d90(a->m, 3230); a->n += 10; return 1; case 20: stub_00386370(a->m); if (!a->f) return 0; a->n += 10; return 1; default: fn_00499d50(a->f44); fn_00419ef0(a->f296); *o = 1; return 1; } return 1; }
