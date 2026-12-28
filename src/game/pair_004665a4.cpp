#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };  struct unk_004665a4_gma30; struct unk_004665a4_gma30_0; 
struct unk_004665a4_gma30 { unk_004665a4_gma30_0* f_0; }; struct unk_004665a4_gma30_0 { u32 f_0; }; extern unk_004665a4_gma30 g_004665a4_0;
extern "C" {
int fn_00041bd0(S*);
static void* __attribute__((noinline)) stub_0045e890(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" int fn_004665a4(S* s) { char* t0; int t1; t0 = (char*)(stub_0045e890((void*)(g_004665a4_0.f_0))); if (t0 != 0) { t1 = (int)(fn_00041bd0(s)); switch (int(g_004665a4_0.f_0->f_0)) { case 4: { FIELD(u32, t0, 88) = t1; return 1; } case 5: { FIELD(u32, t0, 88) = t1; return 1; } case 8: { FIELD(u32, t0, 20) = t1; return 1; } default: { return 1; } } } return 0; }
}
