extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_0024722c { char p[12]; X_0024722c() __asm__("fn_00556538"); X_0024722c(const X_0024722c&); ~X_0024722c() __asm__("fn_00556554"); };
struct N_0024722c { char p[16]; u64 f : 18, g : 1, h : 45; };
extern void* g_p;
extern "C" u8 __attribute__((noinline)) stub_0023a83c(void*, void*, N_0024722c**, N_0024722c**, X_0024722c*) { stub_any(); return 0; }
extern "C" u8 __attribute__((noinline)) stub_002468d8(void*, N_0024722c*, N_0024722c*, X_0024722c*, u8, u8) { stub_any(); return 0; }
extern "C" int fn_0024722c(void* a, u8 b) { int r = 0; void* p = g_p; if (p) { N_0024722c* m = 0; N_0024722c* n = 0; X_0024722c x; if (stub_0023a83c(p, a, &m, &n, &x)) r = stub_002468d8(p, m, n, &x, b, n->g); } return r; }
// as .fn_0024722c 0024722c
