#include "wkc2.h"
#include "wkc2.h"
struct It { char** p; int o; char* get() const { return *p + o; } }; struct W4 { char z[184]; It it; char z1[210]; s8 k; }; extern W4* g_0150c460;
extern "C" { static void __attribute__((noinline)) stub_00945ecc(int p0, void* p1, s8 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" { void fn_00936dd0(char*); void* fn_00c44f64(It*); }
extern "C" int fn_009465d8() { W4* w = g_0150c460; It* t = &w->it; fn_00936dd0(((It*)(t->get() + 16))->get()); stub_00945ecc(1, fn_00c44f64((It*)(t->get() + 16)), w->k); return 1; }
