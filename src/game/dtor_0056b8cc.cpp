extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_0056b8cc { char p[12]; X_0056b8cc() __asm__("fn_00556538"); X_0056b8cc(const X_0056b8cc&); ~X_0056b8cc() __asm__("fn_00556554"); };
extern "C" u16 fn_00559934(void*);
extern "C" int __attribute__((noinline)) stub_005648d0(void*) { stub_any(); return 0; }
extern "C" int __attribute__((noinline)) stub_0056b89c(void*, X_0056b8cc*, u32) { stub_any(); return 0; }
extern "C" int __attribute__((noinline)) stub_0055ea14(void*, void*) { stub_any(); return 0; }
struct T_0056b8cc { int a; u8 b; };
struct Ms_0056b8cc { u32 a; u8 b; void* c; u16 d; Ms_0056b8cc(void* t, u8 k, u16 i) { b = k; a = 3; d = i; c = t; } };
extern "C" void fn_0056b8cc(T_0056b8cc* t) { int n = stub_005648d0(t); for (int i = 0; i != n; i++) { X_0056b8cc x; stub_0056b89c(t, &x, i); Ms_0056b8cc m(t, t->b, fn_00559934(&x)); stub_0055ea14(t, &m); } }
// as .fn_0056b8cc 0056b8cc
