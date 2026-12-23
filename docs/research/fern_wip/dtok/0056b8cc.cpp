extern "C" void stub_any();
#include "wkc2_ref.h"

struct X { char p[12]; X() __asm__("fn_00556538"); X(const X&); ~X() __asm__("fn_00556554"); };
extern "C" u16 fn_00559934(void*);
extern "C" int __attribute__((noinline)) stub_005648d0(void*) { stub_any(); return 0; }
extern "C" int __attribute__((noinline)) stub_0056b89c(void*, X*, u32) { stub_any(); return 0; }
extern "C" int __attribute__((noinline)) stub_0055ea14(void*, void*) { stub_any(); return 0; }
struct T { int a; u8 b; };
struct Ms { u32 a; u8 b; void* c; u16 d; Ms(void* t, u8 k, u16 i) { b = k; a = 3; d = i; c = t; } };
extern "C" void fn_0056b8cc(T* t) { int n = stub_005648d0(t); for (int i = 0; i != n; i++) { X x; stub_0056b89c(t, &x, i); Ms m(t, t->b, fn_00559934(&x)); stub_0055ea14(t, &m); } }
// as .fn_0056b8cc 0056b8cc
