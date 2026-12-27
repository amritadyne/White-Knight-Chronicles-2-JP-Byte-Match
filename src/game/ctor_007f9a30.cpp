#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00046278(void*);
struct Root { virtual ~Root() {} virtual void k(); };
struct Tab { u32 m[16]; void clear() { m[0] = 0; m[1] = 0; m[2] = 0; m[3] = 0; m[4] = 0; m[5] = 0; m[6] = 0; m[7] = 0; m[8] = 0; m[9] = 0; m[10] = 0; m[11] = 0; m[12] = 0; m[13] = 0; m[14] = 0; m[15] = 0; } };
struct D_007f9a30 : Root { char p4[32]; u32 f24; char o[76]; Tab t; char q[68]; u32 f8, fc; u16 g0; char r[14]; bool h0; u8 h1, h2; virtual void k(); D_007f9a30(); };
D_007f9a30::D_007f9a30() { t.clear(); f24 = 0; fn_00046278(o); 
h0=0;
f8=0;
fc=0;
g0=0;
h1=0;
h2=0;
}
struct D_007f9afc : Root { char p4[32]; u32 f24; char o[76]; Tab t; char q[68]; u32 f8, fc; u16 g0; char r[14]; bool h0; u8 h1, h2; virtual void k(); D_007f9afc(); };
D_007f9afc::D_007f9afc() { t.clear(); f24 = 0; fn_00046278(o); 
h0=0;
f8=0;
fc=0;
g0=0;
h1=0;
h2=0;
}
