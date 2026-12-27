#include "wkc2.h"
#include "wkc2.h"
struct P { void* a; }; struct S; typedef void (*CB)(P*, void*, void*); struct S { char z[1972]; int a1972; char z1[4]; u32 on : 1, x : 31; char z2[4]; P* p; CB cb; char z3[184]; char n[512]; u8 k; }; extern "C" { extern char g_01421324[]; bool fn_00158474(void*); void fn_00bc2f30(void*, int, u32); }
extern "C" { static void __attribute__((noinline)) stub_001cfbb4(S* p0, void* p1, void* p2, char* p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); } }
extern "C" { static void __attribute__((noinline)) stub_001d1fd4(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" { static void* __attribute__((noinline)) stub_001d1c18(S* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static void* __attribute__((noinline)) stub_001d1bb8(S* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" int fn_001d2354(S* s, void* a, void* b) { if (!s->p) return 1; if (!fn_00158474(s->p->a)) return 0; fn_00bc2f30(s->n, 0, 512); s->k = 0; stub_001cfbb4(s, a, b, g_01421324); stub_001d1fd4(s, 0); if (s->cb) s->cb(s->p, stub_001d1c18(s), stub_001d1bb8(s)); s->a1972 = 0; s->on = 1; return 1; }
