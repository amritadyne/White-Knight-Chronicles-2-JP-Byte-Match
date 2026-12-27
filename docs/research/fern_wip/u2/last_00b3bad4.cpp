#include "wkc2.h"
typedef unsigned long long u64;
struct Mx { u64 x[3]; bool b; Mx() : b(0) {} };
struct Cv { bool b; int c[2]; Cv() : b(0) {} };
struct Sem { u32 h; bool b; Sem() : b(0) {} };
struct Sp { u32* p; u32 i, n; Sem s; Mx m; Sp() : p(0), i(0), n(0) {} };
struct Qu { u32 a, b; u32 z[2]; Mx m1, m2; Cv c; Qu() : a(0), b(0) {} };
struct H2 { u32 a, b; u32 z[2]; H2() : a(0), b(0) {} };
struct Pr { u32 a, b, c, d, e, f, g, h, i, j, k; Pr() : a(1), b(0x14000), c(52), d(32), e(5), f(5), g(0x140000), h(0x400000), i(384), j(0x180000), k(0x100000) {} };
struct Lk { Mx m1; Cv c1; Mx m2; Cv c2; };
struct T { u32 y[6]; H2 h; Sp sp; Qu q; Sp l1, l2; Pr pr; u32 v348; char w[4216]; Lk lk; u32 t0, t1, t2, t3, t4, t5, t6, t7, t8; T(); };
T::T() { v348 = 0; t0 = 0; t1 = 0; t2 = 0; t3 = 0; t4 = 0; t5 = 0; t6 = 0; t7 = 0; t8 = 0; }
// as ._ZN1TC1Ev 00b3bad4
// as ._ZN1TC2Ev 00b3bbf0
