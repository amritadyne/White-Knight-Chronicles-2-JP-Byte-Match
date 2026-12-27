#include "wkc2.h"
struct W { char z[24]; void* w; }; extern W g_0150aaf4;
extern "C" { static void __attribute__((noinline)) stub_007ad980(void* a0, char* a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); } }
extern "C" { static void __attribute__((noinline)) stub_007ad460(void* a0) { __asm__ volatile ("" : : "r"(a0)); } }
extern "C" { void* fn_00bc2f30(void*, int, u32); void* fn_00bc31f0(void*, const char*); void fn_00078b9c(char*); }
struct K { const char* s; }; struct T { char* b; }; extern "C" u32 fn_000782d4(const char*, int*);
extern "C" void fn_007add70(K* k) { if (k->s) { char b[128]; int n; fn_00bc2f30(b, 0, 128); fn_00bc31f0(b, k->s); fn_00078b9c(b); char* p = b; char* e = 0; int c = 0; bool on = false; while (*p) { u32 ch = fn_000782d4(p, &n); if (ch == 32 || ch == 0xe38080) { if (!on) { e = p; on = true; } c += n; } else { c = 0; on = false; } p += n; } if (on) fn_00bc2f30(e, 0, c); stub_007ad980(g_0150aaf4.w, b); } else stub_007ad460(g_0150aaf4.w); }
