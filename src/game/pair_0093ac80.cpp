#include "wkc2.h"
struct Cb_0093ac80 { Cb_0093ac80() {} virtual ~Cb_0093ac80() {} virtual void k(); };
struct E_0093ac80 { u32 a, b; E_0093ac80() { a = 0; b = 0; } }; template <int N> struct Ar_0093ac80 { E_0093ac80* d; int n; u32 c; E_0093ac80 e[N]; Ar_0093ac80() : d(e), n(0), c(0x80000000u | N) {} };
struct D_0093ac80 : Cb_0093ac80 { u32 z[3]; Ar_0093ac80<128> a; D_0093ac80(); };
D_0093ac80::D_0093ac80() {}
