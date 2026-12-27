#include "wkc2_ref.h"
extern "C" void fn_00032f00(u32);
struct P_0015d82c { u32* p;  ~P_0015d82c() { if (p) { fn_00032f00(*p); p = 0; } } };
struct A_0015d82c { char q[16]; ~A_0015d82c() __asm__("fn_001aa04c"); }; struct B_0015d82c { char q[112]; ~B_0015d82c() __asm__("fn_00bd12d0"); }; struct C_0015d82c { char q[268]; ~C_0015d82c() __asm__("fn_0019f608"); };
struct Z_0015d82c { };
struct D_0015d82c : Z_0015d82c { virtual ~D_0015d82c(); char q[64]; P_0015d82c h; P_0015d82c hs[19]; char q1[472]; A_0015d82c a; B_0015d82c b; C_0015d82c c; P_0015d82c e[2]; };
D_0015d82c::~D_0015d82c() {}
