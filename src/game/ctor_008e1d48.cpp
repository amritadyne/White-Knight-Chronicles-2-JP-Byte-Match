#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bc8ba0(void*);
extern "C" void fn_00bc8bd0(void*);
struct Bs { char p[264]; Bs() __asm__("fn_00bc8bc0"); virtual ~Bs() __asm__("fn_00bc8bb0"); virtual void k(); void fin() { fn_00bc8ba0(this); } };
struct X : Bs { X* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };
struct M { int a; M() { fn_00bc8bd0(this); } };
struct D_008e1d48 { X x; M m; char p276[4004]; u32 f4280; u32 f4284; char p4288[84]; bool f4372; char p4373[1]; bool b[4]; char p4378[2]; u32 f4380; u32 f4384; u32 f4388; u32 f4392; u32 f4396; u32 f4400; u32 f4404; u32 f4408; u32 f4412; u32 f4416; u32 f4420; u32 f4424; int f4428; char p4432[68]; u32 f4500; u32 f4504; float f4508; D_008e1d48(); };
D_008e1d48::D_008e1d48() {
f4280=0;
f4372=0;
f4284=0;
f4384=0;
f4388=0;
f4392=0;
f4396=0;
f4400=0;
f4404=0;
f4408=0;
f4412=0;
f4416=0;
b[0]=0;
b[1]=0;
b[2]=0;
b[3]=0;
f4380=0;
f4424=0;
f4420=0;
f4500=0;
f4428=-1;
f4508=0;
f4504=0;
}
struct D_008e1e74 { X x; M m; char p276[4004]; u32 f4280; u32 f4284; char p4288[84]; bool f4372; char p4373[1]; bool b[4]; char p4378[2]; u32 f4380; u32 f4384; u32 f4388; u32 f4392; u32 f4396; u32 f4400; u32 f4404; u32 f4408; u32 f4412; u32 f4416; u32 f4420; u32 f4424; int f4428; char p4432[68]; u32 f4500; u32 f4504; float f4508; D_008e1e74(); };
D_008e1e74::D_008e1e74() {
f4280=0;
f4372=0;
f4284=0;
f4384=0;
f4388=0;
f4392=0;
f4396=0;
f4400=0;
f4404=0;
f4408=0;
f4412=0;
f4416=0;
b[0]=0;
b[1]=0;
b[2]=0;
b[3]=0;
f4380=0;
f4424=0;
f4420=0;
f4500=0;
f4428=-1;
f4508=0;
f4504=0;
}
