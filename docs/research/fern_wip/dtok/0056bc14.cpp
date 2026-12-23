extern "C" void stub_any();
#include "wkc2_ref.h"

struct X { int a, b, c; X() __asm__("fn_00556538"); ~X() __asm__("fn_00556554"); };
extern "C" u8 fn_0055b318(void*);
extern "C" { void fn_0056e63c(void*); int fn_00559934(X*); void fn_0056ed9c(void*, u16); }
extern "C" int __attribute__((noinline)) stub_005648c8(void*, u32*) { stub_any(); return 0; }
extern "C" u8 __attribute__((noinline)) stub_00560e48(void*, X*, u32) { stub_any(); return 0; }
extern "C" s8 __attribute__((noinline)) stub_005636e8(void*, u16, u32) { stub_any(); return 0; }
struct T { void* p; int a, b; void* q; };
extern "C" void fn_0056bc14(T* t) { u32 a[40]; fn_0056e63c(t->q); int n = stub_005648c8(t->p, a); for (int i = 0; i != n; i++) { X x; stub_00560e48(t->p, &x, a[i]); if (!fn_0055b318(&x)) continue; if (stub_005636e8((void*)x.a, fn_00559934(&x), 0x4DBD6F9C)) { fn_0056ed9c(t->q, fn_00559934(&x)); } } }
// as .fn_0056bc14 0056bc14
