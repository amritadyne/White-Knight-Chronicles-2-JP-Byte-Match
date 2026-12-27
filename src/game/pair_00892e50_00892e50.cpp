#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bc8090(void*); extern "C" void fn_00bc8190(void*);
struct Root { virtual ~Root() {} virtual void k(); };
struct Tab { u32 m[16]; void clear() { m[0] = 0; m[1] = 0; m[2] = 0; m[3] = 0; m[4] = 0; m[5] = 0; m[6] = 0; m[7] = 0; m[8] = 0; m[9] = 0; m[10] = 0; m[11] = 0; m[12] = 0; m[13] = 0; m[14] = 0; m[15] = 0; } };
extern "C" void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc2f30");
struct D_00892e50 : Root { char p[32]; u32 f36; char o[76]; Tab t; char q2[1416]; u32 f1596, f1600, f1604, f1608; char r[85]; bool f1697; char r2[874]; bool f2572; virtual ~D_00892e50(); virtual void k(); void operator delete(void* p) { fn_00bc8190(p); } };
D_00892e50::~D_00892e50() { t.clear(); f36 = 0; fn_00bc8090(o); f1697 = 0; f2572 = 0; f1596 = 0; f1600 = 0; f1608 = 0; }
