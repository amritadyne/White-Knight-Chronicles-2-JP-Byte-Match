#include "wkc2.h"
enum ZE1_ { ZE1__a = 0, ZE1__b = 255 } __attribute__((packed));

enum ZE0_ { ZE0__a = 0, ZE0__b = 255 } __attribute__((packed));

struct P { u64 a[2]; P& operator=(const P& o) { a[0] = o.a[0]; a[1] = o.a[1]; return *this; } }; struct S { char p[16]; P a; char n[64]; u8 b; ZE0_ c; char q[18]; ZE1_ d; }; extern "C" void* fn_00bc31f0(void*, const char*); extern "C" static void __attribute__((noinline)) stub_006a8e38(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static bool __attribute__((noinline)) stub_006a8d98(S* p0) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
int fn_006a8eac(S* s, P* a, const char* n) { stub_006a8e38(s); s->a = *a; s->d = (ZE1_)(1); fn_00bc31f0(s->n, n); s->b = 1; if (stub_006a8d98(s)) { s->c = (ZE0_)(1); return 1; } s->d = (ZE1_)(0); return 0; }
}
