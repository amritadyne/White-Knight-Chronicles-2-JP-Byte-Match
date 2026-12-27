#include "wkc2_ref.h"
extern "C" void fn_00032f00(u32);
struct P_0015d114 { u32* p;  void set(u32* q) { if (p) fn_00032f00(*p); p = q; } ~P_0015d114() { if (p) { fn_00032f00(*p); p = 0; } } };
struct A_0015d114 { char q[16]; ~A_0015d114() __asm__("fn_001aa04c"); }; struct B_0015d114 { char q[112]; ~B_0015d114() __asm__("fn_00bd12d0"); }; struct C_0015d114 { char q[268]; ~C_0015d114() __asm__("fn_0019f608"); };
struct Z_0015d114 { };
struct D_0015d114 : Z_0015d114 { virtual ~D_0015d114(); char q[64]; P_0015d114 h; P_0015d114 hs[19]; char q1[472]; A_0015d114 a; B_0015d114 b; C_0015d114 c; P_0015d114 e[2]; };
D_0015d114::~D_0015d114() {}
