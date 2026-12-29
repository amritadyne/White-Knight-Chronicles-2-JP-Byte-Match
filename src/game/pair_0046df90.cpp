#include "wkc2.h"
struct Sv { u32 t, v; };
extern "C" int fn_00041b4c(Sv*);
extern "C" float fn_00041b94(Sv*);
extern "C" const char* fn_00041bd0(Sv*);
struct E40 { char p[8]; u8 b8; union { float f[7]; char u229_0; }; }; struct X { u32 z; E40* k4; }; struct G { X* k0; u32 k4; }; extern G g_014fab58;
extern "C" int fn_0046df90(Sv* a, int n) { E40* e = &g_014fab58.k0->k4[g_014fab58.k4]; switch (e->b8) { case 0: if (n == 5) { float f0 = fn_00041b94(a++); float f1 = fn_00041b94(a++); float f2 = fn_00041b94(a++); float f3 = fn_00041b94(a++); float f4 = fn_00041b94(a); e->f[0] = f0; e->f[1] = f1; e->f[2] = f2; e->f[3] = f3; e->f[4] = f4; } break; case 2: if (n == 7) { float f0 = fn_00041b94(a++); float f1 = fn_00041b94(a++); float f2 = fn_00041b94(a++); float f3 = fn_00041b94(a++); float f4 = fn_00041b94(a++); float f5 = fn_00041b94(a++); float f6 = fn_00041b94(a); e->f[0] = f0; e->f[3] = f3; e->f[2] = f2; e->f[4] = f4; e->f[5] = f5; e->f[1] = f1; e->f[6] = f6;  } break; } return 1; }
