#include "wkc2_ref.h"

struct Rt { virtual ~Rt() {} };
extern "C" int fn_0105afe8(void*, void*);
struct A { u32 a, b; char n[8]; };
static inline void name(char* n, const char* s) { __builtin_strcpy(n, s); }
struct D : Rt { int x; int m; D(int); virtual ~D(); };
D::D(int k) : x(k) { A a; a.a = 1; a.b = 32; a.n[0] = 0;__builtin_strcpy(a.n, "abcdefg"); fn_0105afe8(&m, &a); }
// as ._ZN1DC1Ei 000375e0
