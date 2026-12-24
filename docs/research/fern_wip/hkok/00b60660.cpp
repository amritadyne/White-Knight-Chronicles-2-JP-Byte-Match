extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Rb { virtual void v0(); inline ~Rb() {} }; struct Rd : Rb { u32 z[34]; Rd(void* const&) __asm__("fn_00ae4b2c"); virtual void v0(); inline ~Rd() {} };
struct T; extern "C" { void* fn_00bcdf30(u32, u32); static __attribute__((noinline)) bool fn_00b604a0(T* t, Rd* d) { __asm__("" : : "r"(t), "r"(d)); stub_any(); bool r; __asm__("" : "=r"(r)); return r; } }
struct T { bool ok; void* a4; u32 a8, a12, a16, a20, a24, a28, a32, a36; void* a40; u32 a44, a48, a52, a56; T(void* p, u32 x); };
T::T(void* p, u32 x) : ok(false), a4(0), a8(0), a12(0), a16(0), a20(0), a24(0), a28(0), a32(0), a36(0), a44(16384), a52(0), a56(0) { a40 = fn_00bcdf30(16, 16384); a48 = 0; void* q = p; Rd d(q); if (fn_00b604a0(this, &d)) { a4 = p; a8 = x; ok = true; } else ok = false; }
// as ._ZN1TC1EPvj 00b60660
