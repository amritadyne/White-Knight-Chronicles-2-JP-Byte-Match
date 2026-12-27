#include "wkc2.h"
extern "C" void stub_any();
#include "wkc2_ref.h"
struct X_00568c14 { int a, b, c; X_00568c14() __asm__("fn_00556538"); ~X_00568c14() __asm__("fn_00556554"); };
struct T_00568c14 { char z[24]; void* h; char z1[127664]; void* q; }; extern "C" { u8 fn_0055b318(X_00568c14*); u16 fn_00559934(X_00568c14*); void __attribute__((noinline)) stub_005609a8(void*, void*) { stub_any(); } int __attribute__((noinline)) stub_005648c8(void*, u32*) { stub_any(); return 0; } u8 __attribute__((noinline)) stub_00560e48(void*, X_00568c14*, u32) { stub_any(); return 0; } void* __attribute__((noinline)) stub_0055eb2c(void*, u16) { stub_any(); return 0; } void __attribute__((noinline)) stub_00563354(void*, void*, u16) { stub_any(); } }
extern "C" void fn_00568c14(T_00568c14* t) { u32 a[40]; stub_005609a8(t->q, t->h); int n = stub_005648c8(t, a); for (int i = 0; i != n; i++) { X_00568c14 x; stub_00560e48(t, &x, a[i]); if (!fn_0055b318(&x)) continue; void* z = stub_0055eb2c(t->q, fn_00559934(&x)); if (z) stub_00563354(z, t->h, fn_00559934(&x)); } }
