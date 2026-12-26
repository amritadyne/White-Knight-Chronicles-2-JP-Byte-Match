#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bc8090(void*);
struct Root { virtual ~Root() {} virtual void k(); };
extern "C" void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc80a0");
struct D_008c6938 : Root { char p[32]; u32 f36; char o[76]; char o2[76]; char q[108]; char buf[128]; u32 x : 1, a : 1, y : 1, b : 1, z : 28; char r[24]; u16 f456; char s[1723]; u8 f2181; D_008c6938(); virtual void k(); };
D_008c6938::D_008c6938() { memset(buf, 0, 128);
a = 0;
f36 = 0;
f456 = 0;
f2181 = 0;
b = 0;
fn_00bc8090(o); fn_00bc8090(o2); }
struct D_008c69e4 : Root { char p[32]; u32 f36; char o[76]; char o2[76]; char q[108]; char buf[128]; u32 x : 1, a : 1, y : 1, b : 1, z : 28; char r[24]; u16 f456; char s[1723]; u8 f2181; D_008c69e4(); virtual void k(); };
D_008c69e4::D_008c69e4() { memset(buf, 0, 128);
a = 0;
f36 = 0;
f456 = 0;
f2181 = 0;
b = 0;
fn_00bc8090(o); fn_00bc8090(o2); }
