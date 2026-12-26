#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00046278(void*);
struct Root { virtual ~Root() {} virtual void k(); };
extern "C" void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc2f30");
struct O { char c[76]; void reset() { fn_00046278(this); } };
struct D_00610f8c : Root { char p[832]; u32 f836; O o; char buf[64]; u32 f980; char q[168]; float f1152; u32 a : 2, b : 2, c : 2, d : 26; D_00610f8c(); virtual void k(); };
D_00610f8c::D_00610f8c() { memset((char*)this + 916, 0, 128);
O* t;
a = 0;
t = &o;
c = 0;
f1152 = 0;
f836 = 0;
f980 = 0;
t->reset(); }
struct D_00613320 : Root { char p[832]; u32 f836; O o; char buf[64]; u32 f980; char q[168]; float f1152; u32 a : 2, b : 2, c : 2, d : 26; D_00613320(); virtual void k(); };
D_00613320::D_00613320() { memset((char*)this + 916, 0, 128);
O* t;
a = 0;
t = &o;
c = 0;
f1152 = 0;
f836 = 0;
f980 = 0;
t->reset(); }
