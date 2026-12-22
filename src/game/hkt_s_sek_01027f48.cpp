#include "wkc2.h"
#include "wkc2_xstring.h"
struct Mb { void* a; u16 b, c; }; struct Fp { int o; Mb s; }; extern "C" const int bo_01027f48; extern "C" Fp fz_01027f48; extern "C" Mb mz_01027f48;
struct Ps { int o; Fp f; Mb s; Ps(int x) : o(x), f(fz_01027f48), s(mz_01027f48) {} Ps(Mb t, Fp p) : o(0), f(p), s(t) {} };
extern "C" Ps fn_01027f48(void* t, Ps p, int m) { return Ps(bo_01027f48); }
