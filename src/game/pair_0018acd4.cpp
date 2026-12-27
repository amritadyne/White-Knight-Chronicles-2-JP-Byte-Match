#include "wkc2.h"
#include "wkc2_vmath.h"

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
template<class T> static inline const T& mn(const T& a, const T& b) { if (b < a) return b; return a; } template<class T> static inline const T& mx(const T& a, const T& b) { if (a < b) return b; return a; } struct A { char p[112]; u32 n; };
extern "C" float fn_0018acd4(A* a, int x) { int n = a->n; return (float)mx(mn(x, n), 0) / (float)a->n; }
