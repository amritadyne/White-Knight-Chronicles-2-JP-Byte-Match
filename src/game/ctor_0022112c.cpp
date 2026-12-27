#include "wkc2.h"
extern "C" void stub_any();
extern "C" int fn_00036144(u32, u32);
struct B { char p[4]; u32 b : 7, c : 25; B() __asm__("fn_0003305c"); virtual ~B() __asm__("fn_00032ff0"); virtual void k(); u8 get() const { return b; } };
struct D_0022112c : B { void* f12; int f16, f20; u8 f24, f25; u16 f26; D_0022112c(void* a, u8 b, u16 c); virtual void k(); };
D_0022112c::D_0022112c(void* a, u8 bb, u16 cc) {
f12 = 0;
f16 = -1;
f20 = -1;
f25 = bb;
f26 = cc;
if (a) f16 = fn_00036144((u32)a, -1);
f24 = get(); }
struct D_00221208 : B { void* f12; int f16, f20; u8 f24, f25; u16 f26; D_00221208(void* a, u8 b, u16 c); virtual void k(); };
D_00221208::D_00221208(void* a, u8 bb, u16 cc) {
f12 = 0;
f16 = -1;
f20 = -1;
f25 = bb;
f26 = cc;
if (a) f16 = fn_00036144((u32)a, -1);
f24 = get(); }
