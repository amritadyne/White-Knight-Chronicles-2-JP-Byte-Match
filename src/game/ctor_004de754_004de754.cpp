#include "wkc2.h"
// Stands in for the declarations of the original's headers: their number decides the order of some operands.
template <int N> struct header_decls : header_decls<N - 1> {};
template <> struct header_decls<0> {};
template struct header_decls<1>;
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_004da730(void*) { __asm__(""); }
extern "C" void __attribute__((noinline)) stub_004db1c4(void*) { stub_any(); }
#include "wkc2_ref.h"
struct RD { RefBlock<2>* p; ~RD() { ((Ref<2>*)this)->free(); } };
struct S_004de754 { RD a; char p[140]; S_004de754() { stub_004da730(this); } };
struct D_004de754 { char p[64]; S_004de754 a; struct Q { char r[36]; S_004de754 b; Q() {} } q; D_004de754(); };
D_004de754::D_004de754() { stub_004db1c4(this); }
