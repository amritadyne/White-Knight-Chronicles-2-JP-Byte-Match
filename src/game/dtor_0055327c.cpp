#include "wkc2_ref.h"

struct X_0055327c { char p[12]; X_0055327c() __asm__("fn_00556538"); X_0055327c(const X_0055327c&); ~X_0055327c() __asm__("fn_00556554"); };
extern "C" u8 fn_0055b318(void*);
extern "C" void* fn_00558084(void*);
extern "C" void* fn_002e9830(void*);
extern "C" X_0055327c __attribute__((noinline)) stub_00552830(void*) { return X_0055327c(); }
struct G2_0055327c { void* a; };
extern G2_0055327c* g_g;
extern "C" void* fn_0055327c() { void* a = 0; if (g_g->a) a = fn_002e9830(g_g->a); X_0055327c x = stub_00552830(a); if (fn_0055b318(&x)) return fn_00558084(&x); return 0; }
// as .fn_0055327c 0055327c
