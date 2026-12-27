#include "wkc2.h"
struct V16 { u32 a[15]; u32 n; void clr() { __builtin_memset(this, 0, 64); } V16() { clr(); } };
struct Cb { char n[31]; u8 z; Cb() {} virtual ~Cb() {} virtual void k(); };
struct M { char c[76]; M() __asm__("fn_00bc8090"); };
struct D_00836d70 : Cb { int i; M m; V16 v; int a, b; s16 c, d; float e, f; bool g, h; s16 j, k; s16 q; float l; bool o; D_00836d70(); virtual ~D_00836d70(); virtual void k2(); };
D_00836d70::D_00836d70() : i(0), a(0), b(0), c(0), d(0), e(0), f(0), g(0), h(0), j(0), k(0), l(0), o(0) {}
