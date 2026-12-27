#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_00804e78(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } struct T { char p[404]; void* h; }; struct Q { char p[280]; T t; }; struct S { char p[6372]; Q* q; char r[25]; u8 f; }; extern "C" void fn_0004fe94(void*, void*, int, float);
extern "C" void fn_00806d50(S* s) { T* t = &s->q->t; if (t) { void* h = t->h; if (s->f) { stub_00804e78(s, t); fn_0004fe94(t, h, 33, 0.0f); } } }
