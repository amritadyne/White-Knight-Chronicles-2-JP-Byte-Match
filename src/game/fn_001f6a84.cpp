#include "wkc2.h"
// Stands in for the declarations of the original's headers: their number decides the order of some operands.
template <int N> struct header_decls : header_decls<N - 1> {};
template <> struct header_decls<0> {};
template struct header_decls<2>;
extern "C" void stub_any();
struct Rt { int a, b; ~Rt(); };
#include "wkc2_ref.h"

extern "C" void wkc2_may_throw();
extern "C" __attribute__((noinline)) Ref<2> stub_001f62f4(u32 a, u32 b, u32 c) { stub_any(); return Ref<2>(); }
extern "C" __attribute__((noinline)) Rt stub_001f6518(u32 a, const Ref<2>& r, void* d, void* e) { stub_any(); __asm__(""); return Rt(); }
extern "C" Rt fn_001f6a84(u32 a, u32 b, u32 c, void* d, void* e) { Ref<2> r = stub_001f62f4(a, b, c); return stub_001f6518(a, r, d, e); }
