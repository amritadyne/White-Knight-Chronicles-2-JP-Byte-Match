#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00046278(void*);
struct Root { virtual ~Root() {} virtual void k(); };
struct Tab { u32 m[16]; void clear() { m[0] = 0; m[1] = 0; m[2] = 0; m[3] = 0; m[4] = 0; m[5] = 0; m[6] = 0; m[7] = 0; m[8] = 0; m[9] = 0; m[10] = 0; m[11] = 0; m[12] = 0; m[13] = 0; m[14] = 0; m[15] = 0; } };
extern "C" void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc2f30");
struct D_006a5064 : Root { char p[32]; u32 f36; char o[76]; char q[168]; u32 f284; Tab t; char q2[984]; u32 f1336, f1340; char r[12]; u32 b0 : 1, b1 : 1, b2 : 1, b3 : 29; u32 f1360; D_006a5064(); virtual void k(); };
D_006a5064::D_006a5064() { t.clear(); f36 = 0; fn_00046278(o);
b0=0;
b2=0;
f284=0;
f1336=0;
f1340=0;
f1360=0;
memset((char*)this+310, 0, 512);
}
struct D_006a514c : Root { char p[32]; u32 f36; char o[76]; char q[168]; u32 f284; Tab t; char q2[984]; u32 f1336, f1340; char r[12]; u32 b0 : 1, b1 : 1, b2 : 1, b3 : 29; u32 f1360; D_006a514c(); virtual void k(); };
D_006a514c::D_006a514c() { t.clear(); f36 = 0; fn_00046278(o);
b0=0;
b2=0;
f284=0;
f1336=0;
f1340=0;
f1360=0;
memset((char*)this+310, 0, 512);
}
