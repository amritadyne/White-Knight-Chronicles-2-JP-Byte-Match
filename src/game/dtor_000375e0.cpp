#include "wkc2_ref.h"

struct Rt_000375e0 { virtual ~Rt_000375e0() {} };
extern "C" int fn_0105afe8(void*, void*);
struct A_000375e0 { u32 a, b; char n[8]; };
static inline void name(char* n, const char* s) { __builtin_strcpy(n, s); }
struct D_000375e0 : Rt_000375e0 { int x; int m; D_000375e0(int); virtual ~D_000375e0(); };
D_000375e0::D_000375e0(int k) : x(k) { A_000375e0 a; a.a = 1; a.b = 32; a.n[0] = 0;__builtin_strcpy(a.n, "abcdefg"); fn_0105afe8(&m, &a); }
// as ._ZN10D_000375e0C1Ei 000375e0
