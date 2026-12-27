#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bc8090(void*);
struct Root { virtual ~Root() {} virtual void k(); };
extern "C" void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc80a0");

struct V { u32 a, b, c, d, e; void clear() { a = 0; b = 0; c = 0; d = 0; e = 0; } V() { clear(); } };
struct D_00825d48 : Root { char p[40]; u32 f44; char o[76]; V v; u8 f144; char q[3916]; char b1[512], b2[512], b3[512]; D_00825d48(); virtual void k(); };
D_00825d48::D_00825d48() { f144 = 0; f44 = 0; fn_00bc8090(o); v.clear(); memset(b1, 0, 512); memset(b2, 0, 512); memset(b3, 0, 512); }
struct D_00826a4c : Root { char p[40]; u32 f44; char o[76]; V v; u8 f144; char q[3916]; char b1[512], b2[512], b3[512]; D_00826a4c(); virtual void k(); };
D_00826a4c::D_00826a4c() { f144 = 0; f44 = 0; fn_00bc8090(o); v.clear(); memset(b1, 0, 512); memset(b2, 0, 512); memset(b3, 0, 512); }
