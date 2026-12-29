#include "wkc2.h"
typedef __vector float vf4;
extern "C" { extern vf4 g_011dbea0; void fn_00071b5c(void*, float, float, float); void fn_00071b48(void*); }
extern "C" static void __attribute__((noinline)) stub_0052f464(void* p0) { __asm__ volatile ("" : : "r"(p0)); }

struct B0 { virtual void k(); char p[444]; B0(const char*) __asm__("fn_00537038"); ~B0() __asm__("fn_00536340"); };
struct M1 { char p[40]; M1() { stub_0052f464(this); } }; struct M2 { char p[20]; M2(float a, float b, float c) __asm__("fn_00071b5c"); }; struct M3 { char p[36]; M3() __asm__("fn_00071b48"); };
struct F4 { float x, y, z, w; F4(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } };
struct D_0052fcec : B0 { M1 m1; M2 m2; vf4 v512; char q0[16]; float f544, f548, f552, f556, f560, f564, f568, f572; vf4 v576; float f592, f596; u32 k600; float f604; F4 q608; float f624, f628; u8 b632, b633; char q1[140]; u32 k776; char q2[12]; u8 b792; char q3[23]; M3 m3; float f852, f856; vf4 v864, v880; char q4[4]; float f900; M3 m4; D_0052fcec(); virtual void k(); };
D_0052fcec::D_0052fcec() : B0("BattleCamera"), m2(80.0f, -1.57079637f, 0.0f), v512((vf4){0,0,0,0}), f544(1.83259571f), f548(0.87266463f), f552(100), f556(-9), f560(15), f564(1.30899692f), f568(-0.69813168f), f572(0.25f), v576(g_011dbea0), f592(0), f596(30), k600(0), f604(0), q608(0, 0, 0.01f, 5), f624(0), f628(0), b633(0), k776(0), b792(0), f852(0), f856(0), v864((vf4){0,0,0,0}), v880((vf4){0,0,0,0}), f900(0) { }
