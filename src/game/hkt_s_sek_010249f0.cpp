#include "wkc2.h"
#include "wkc2_xstring.h"
struct Mb { void* a; u16 b, c; }; struct Fp { int o; Mb s; }; extern "C" const int bo_010249f0; extern "C" Fp fz_010249f0; extern "C" Mb mz_010249f0;
struct Ps { int o; Fp f; Mb s; Ps(int x) : o(x), f(fz_010249f0), s(mz_010249f0) {} Ps(Mb t, Fp p) : o(0), f(p), s(t) {} };
extern "C" Ps fn_010249f0(void* t, Ps p, int m) { return Ps(bo_010249f0); }
