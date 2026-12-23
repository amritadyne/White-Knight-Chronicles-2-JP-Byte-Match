#include "wkc2_ref.h"

struct Rt_0003782c { virtual ~Rt_0003782c() {} };
extern "C" int fn_0105afe8(void*, void*);
struct A_0003782c { u32 a, b; char n[8]; };
static inline void name(char* n, const char* s) { __builtin_strcpy(n, s); }
struct D_0003782c : Rt_0003782c { int x; int m; D_0003782c(int); virtual ~D_0003782c(); };
D_0003782c::D_0003782c(int k) : x(k) { A_0003782c a; a.a = 1; a.b = 32; a.n[0] = 0;__builtin_strcpy(a.n, "abcdefg"); fn_0105afe8(&m, &a); }
// as ._ZN10D_0003782cC1Ei 0003782c
