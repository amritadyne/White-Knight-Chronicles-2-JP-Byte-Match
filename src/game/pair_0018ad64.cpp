#include "wkc2.h"
#include "wkc2_vmath.h"

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
template<class T> static inline const T& mn(const T& a, const T& b) { return b < a ? b : a; } template<class T> static inline const T& mx(const T& a, const T& b) { return a < b ? b : a; } struct A { char p[116]; u32 n; };
extern "C" float fn_0018ad64(A* a, int x) { int n = a->n; return (float)mx(mn(x, n), 0) / (float)a->n; }
