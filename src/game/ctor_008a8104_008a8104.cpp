#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bc8ba0(void*);
extern "C" void fn_00bc8bd0(void*);
extern "C" void __attribute__((noinline)) stub_0089fa30(void*) { __asm__(""); }
struct Bs { char p[264]; Bs() __asm__("fn_00bc8bc0"); virtual ~Bs() __asm__("fn_00bc8bb0"); virtual void k(); void fin() { fn_00bc8ba0(this); } };
struct X : Bs { X* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };
struct M { int a; M() { fn_00bc8bd0(this); } };
extern "C" void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc80a0");
extern "C" char* strcpy(char*, const char*);
struct D_008a8104 { X x; M m; char p276[4004]; u32 f4280; u32 f4284; char p4288[16]; char c[6712]; u32 f11016; u32 f11020; char p11024[24]; bool f11048; char p11049[290]; char s[10]; char p11349[3]; u32 f11352; char b[640]; D_008a8104(); };
D_008a8104::D_008a8104() {
stub_0089fa30(c);
f4280=0;
f11048=0;
f4284=0;
f11016=0;
f11020=0;
f11352=0;
memset(b, 0, 640); __builtin_strcpy(s, "[btn_tri]");
}
