extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Rb_00b60660 { virtual void v0(); inline ~Rb_00b60660() {} }; struct Rd_00b60660 : Rb_00b60660 { u32 z[34]; Rd_00b60660(void* const&) __asm__("fn_00ae4b2c"); virtual void v0(); inline ~Rd_00b60660() {} };
struct T_00b60660; extern "C" { void* fn_00bcdf30(u32, u32); static __attribute__((noinline)) bool stub_fn_00b604a0(T_00b60660* t, Rd_00b60660* d) { __asm__("" : : "r"(t), "r"(d)); stub_any(); bool r; __asm__("" : "=r"(r)); return r; } }
struct T_00b60660 { bool ok; void* a4; u32 a8, a12, a16, a20, a24, a28, a32, a36; void* a40; u32 a44, a48, a52, a56; T_00b60660(void* p, u32 x); };
T_00b60660::T_00b60660(void* p, u32 x) : ok(false), a4(0), a8(0), a12(0), a16(0), a20(0), a24(0), a28(0), a32(0), a36(0), a44(16384), a52(0), a56(0) { a40 = fn_00bcdf30(16, 16384); a48 = 0; void* q = p; Rd_00b60660 d(q); if (stub_fn_00b604a0(this, &d)) { a4 = p; a8 = x; ok = true; } else ok = false; }
// as ._ZN10T_00b60660C1EPvj 00b60660
