#include "wkc2.h"
#include "wkc2_ref.h"
extern "C" void stub_any();
extern "C" void fn_004c8f2c(void*, int, int);
extern "C" Res fn_00bc49d0(const char*, int);
extern "C" void fn_004c937c(void*, int);
extern "C" void __attribute__((noinline)) stub_004c84a4(void*, const char*, const Res&) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_004c6ef4(void*) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_004c751c(void*, const char*, void*) { stub_any(); }
struct A { char p[12]; void* f12; char q[352]; u32 a[10]; char z[2]; u16 n; };
extern "C" void fn_004c87f0(A* t, const char* n) { u32 p = t->a[t->n++]; if (p == 0) { if (t->f12) fn_004c8f2c(t->f12, 0, 1); { Res r = fn_00bc49d0(n, 0); stub_004c84a4(t, n, r); } stub_004c6ef4(t); fn_004c937c(t->f12, 0); } else stub_004c751c(t, n, (void*)p); }
