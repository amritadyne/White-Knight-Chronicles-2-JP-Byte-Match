#include "wkc2.h"
// Stands in for the declarations of the original's headers: their number decides the order of some operands.
template <int N> struct header_decls : header_decls<N - 1> {};
template <> struct header_decls<0> {};
template struct header_decls<2>;
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_002ac4ac(void*) { stub_any(); }
#include "wkc2_ref.h"
struct E_002ae64c { char p[312]; Res a, b; };
struct D_002ae64c { char p[1032]; E_002ae64c e[2]; char q[184]; Res r; ~D_002ae64c(); };
D_002ae64c::~D_002ae64c() { stub_002ac4ac(this); }
