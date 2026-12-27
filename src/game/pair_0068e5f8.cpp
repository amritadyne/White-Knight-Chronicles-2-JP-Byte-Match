#include "wkc2.h"
template <int N> struct header_decls : header_decls<N - 1> {};
template <> struct header_decls<0> {};
template struct header_decls<73>;
#include "wkc2_ref.h"
struct A { char p[152]; Ref<2> r; u32 a, b; };
extern "C" void fn_0068e5f8(A* t) { t->r = Ref<2>(); t->a = 0; t->b = 0; }
