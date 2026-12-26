#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00046278(void*);
extern "C" void __attribute__((noinline)) stub_00610f8c(void*) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_006136c0(void*) { __asm__(""); }
struct Root { virtual ~Root() {} virtual void k(); };
extern "C" void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc2f30");
struct O { char c[76]; void reset() { fn_00046278(this); } };
struct M_006138c8 { char p[1160]; M_006138c8() { stub_00610f8c(this); } ~M_006138c8() { stub_006136c0(this); } };
struct D_006138c8 : Root { char p[32]; u32 f36; M_006138c8 m; O o; char b1[128]; char q[392]; u32 f1796, f1800; char r[8]; u16 f1812, f1814; char s[16]; u32 f1832; char u[8]; u32 f1844; char v[20]; char b2[896]; char b3[256]; D_006138c8(); virtual void k(); };
D_006138c8::D_006138c8() { memset(b1, 0, 128); f36 = 0; o.reset();
f1832=0;
f1796=0;
f1800=0;
f1812=0;
f1814=0;
f1844 &= 0x30dfffff;
memset(b2, 0, 896); memset(b3, 0, 256); }
