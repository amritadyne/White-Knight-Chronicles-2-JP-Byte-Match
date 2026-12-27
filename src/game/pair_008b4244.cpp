#include "wkc2.h"
template <int N> struct header_decls : header_decls<N - 1> {};
template <> struct header_decls<0> {};
template struct header_decls<113>;
struct U { char z[404]; void* q; }; struct S { char z[118]; s16 x; }; extern "C" { u64 fn_00bc8c70(U*, int, int); void fn_00bc8110(U*, void*, u32, int, bool);
extern "C" void fn_008b4244(S* s, U* u) { if (!u) return; __typeof__(u->q) x_0 = u->q; void* q = x_0; for (u32 i = 0; 2 > i; i++) { bool b = s->x == i; fn_00bc8110(u, q, fn_00bc8c70(u, 112, 600) + i, 1, b); }} }
