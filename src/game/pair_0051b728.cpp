#include "wkc2.h"
struct PA0; struct PB0;
typedef __vector float vf4; static inline vf4 vsplat(float x) { return (vector float){x, x, x, x}; }
extern "C" { void fn_00bc3740(void*); }
struct Rc { u16* p; Rc() : p(0) {} ~Rc() { if (p) { fn_00bc3740(p); p = 0; } } };
struct F2 { union { struct { float x, y; }; float zv_[2]; }; F2() {} F2(float a, float b) { x = a; y = b; } };
struct M { s8 p[138]; s8 b138; s8 q[60]; M() __asm__("fn_000cf47c"); void s(u8 x) { b138 = x; } ~M() __asm__("fn_000cda8c"); void a() __asm__("fn_000cd5a0"); void b(float) __asm__("fn_000cd1f8"); void c(float) __asm__("fn_000cd1e0"); void d(float) __asm__("fn_000cd1c8"); void e(float) __asm__("fn_000cd1b0"); void f(vf4*) __asm__("fn_000cd234"); };
struct B0 { virtual void k(); u16* q4; bool b8; s8 q[55]; B0(int, int) __asm__("fn_0051a6d0"); ~B0() __asm__("fn_005195c8"); };
struct D_0051b728 : B0 { M m; u8 q0[4]; Rc r; int k272; F2 a, b; float f292, f296; u8 b300; F2 c; float f312, f316; bool b320, b321, b322; s8 q1[64]; void* k388; u8 b392, b393; float f396, f400, f404, f408, f412, f416; bool b420; D_0051b728(); virtual void k(); };
D_0051b728::D_0051b728() : B0(12, 1), k272(-1), a(0, 0), b(0, 0), f292(0), f296(0), b300(0), c(1, 1), b320(0), b321(0) { b322 = 0; k388 = 0; f312 = 0; b420 = 0; f316 = 0; f408 = 1; f412 = 1; f416 = 0;  M& mm = m; vf4 v = vsplat(1.0f); mm.a(); mm.b(0.0f); mm.c(0.0f); mm.d(1280.0f); mm.e(720.0f); mm.f(&v); f404 = 1; f400 = 0; mm.b138 = 1; f396 = 0; b392 = 0; b393 = 0; b8 = 0;  }
