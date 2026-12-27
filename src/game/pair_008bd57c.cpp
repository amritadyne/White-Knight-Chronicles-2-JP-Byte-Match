#include "wkc2.h"
extern "C" void stub_any(); extern "C" void fn_00bc8090(void*);
struct Root { virtual ~Root() {} virtual void k(); };
struct Tab { u32 m[16]; void clear() { m[0] = 0; m[1] = 0; m[2] = 0; m[3] = 0; m[4] = 0; m[5] = 0; m[6] = 0; m[7] = 0; m[8] = 0; m[9] = 0; m[10] = 0; m[11] = 0; m[12] = 0; m[13] = 0; m[14] = 0; m[15] = 0; } };
struct D_008bd57c : Root { char p4[32]; u32 f24; char o[76]; Tab t; int a180, a184; char q[8]; int a196; char r[8]; float a208; char s[4]; bool b216, b217, b218, b219; virtual void k(); D_008bd57c(); };
D_008bd57c::D_008bd57c() { t.clear(); f24 = 0; fn_00bc8090(o); 
a180 = 1;
a196 = -1;
b216 = 0;
b219 = 0;
a184 = 0;
b217 = 0;
b218 = 0;
a208 = 0;
}
