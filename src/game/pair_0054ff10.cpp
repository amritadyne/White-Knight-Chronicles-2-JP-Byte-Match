#include "wkc2.h"
struct P { char p[37]; u8 b; }; struct R { P* k; R() { k = 0; } }; struct Q1 { u32 z; u8 a; char p[19]; void* m; }; extern "C" { int fn_005b48b8(void*, int, R*); void fn_00572b14(void*, u8); void fn_0055ea04(Q1*); } extern "C" static void* __attribute__((noinline)) stub_0054bd4c() { void* r; __asm__ volatile ("" : "=r"(r) : ); return r; }
extern "C" static void __attribute__((noinline)) stub_0054ba3c(int p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static Q1* __attribute__((noinline)) stub_0054bb50() { Q1* r; __asm__ volatile ("" : "=r"(r) : ); return r; }
extern "C" static bool __attribute__((noinline)) stub_0054d808() { bool r; __asm__ volatile ("" : "=r"(r) : ); return r; }

extern "C" {
extern "C" void fn_0054ff10() { void* m = stub_0054bd4c(); R l[128]; int r = fn_005b48b8(m, 10, l); if (r != 1) return; l[0].k->b = r; stub_0054ba3c(15); Q1* q = stub_0054bb50(); fn_00572b14(q->m, q->a); if (stub_0054d808()) fn_0055ea04(q); }
}
