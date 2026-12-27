#include "wkc2_ref.h"
extern "C" void fn_00032f00(u32);
struct P_0015f8d4 { u32* p;  void free() { if (p) { fn_00032f00(*p); p = 0; } } P_0015f8d4() { p = 0; } ~P_0015f8d4() { free(); } };
struct A_0015f8d4 { char q[16]; ~A_0015f8d4() __asm__("fn_001aa04c"); }; struct B_0015f8d4 { char q[112]; ~B_0015f8d4() __asm__("fn_00bd12d0"); }; struct C_0015f8d4 { char q[268]; ~C_0015f8d4() __asm__("fn_0019f608"); };
struct Z_0015f8d4 { };
struct D_0015f8d4 : Z_0015f8d4 { virtual ~D_0015f8d4(); char q[64]; P_0015f8d4 h; P_0015f8d4 hs[19]; char q1[472]; A_0015f8d4 a; B_0015f8d4 b; C_0015f8d4 c; P_0015f8d4 e[2]; };
D_0015f8d4::~D_0015f8d4() {}
