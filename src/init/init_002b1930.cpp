#include "wkc2.h"
extern "C" { void fn_00bc2ea0(void*); void fn_00bc2eb0(void*); void fn_00bc2ec0(void*); void fn_00bc2ed0(void*); u32 fn_000769b4(void*, const char*, int, int, int, int); extern char g_011aff30[]; }
struct A { char c; A() { fn_00bc2ea0(this); } ~A() { fn_00bc2ed0(this); } };
struct B { char c; B() { fn_00bc2eb0(this); } ~B() { fn_00bc2ec0(this); } };
inline u32 H(const char* s) { return fn_000769b4(g_011aff30, s, 0, -1, 0, 0); }
extern "C" { void fn_002e03c0(void*); }
struct Ba { Ba() {} virtual ~Ba() {} }; struct Bc { Bc() {} virtual ~Bc() {} };
struct Cl2; struct Al : Ba { int n; u32 h[49]; inline __attribute__((always_inline)) Al(); virtual ~Al() {} }; struct Cl : Bc { char z[12]; Cl() __asm__("fn_002e03c0"); ~Cl() {} };
struct V4 { vector unsigned int v; V4() { v = (vector unsigned int)(0); } };
extern char p0[48]; extern Al al; extern Cl cl; extern V4 vv; extern char p1[272]; extern "C" void stub_place(void** q) { q[0] = p0; q[1] = &al; q[2] = &cl; q[3] = &vv; q[4] = p1; }
static A a; static B b; char p0[48]; char p1[272];
inline Al::Al() { n = 0; h[0] = H("f03bk_hou2"); h[1] = H("f03sub02c1_Instance"); h[2] = H("f03sub02d1_Instance"); h[3] = H("cylinder_broken"); h[4] = H("f03bk_hou2"); h[5] = H("f03sub02c2_Instance"); h[6] = H("f03sub02d2_Instance"); h[7] = H("cylinder_broken"); h[8] = H("f03bk_hou2"); h[9] = H("f03sub02c3_Instance"); h[10] = H("f03sub02d3_Instance"); h[11] = H("cylinder_broken"); h[12] = H("f03bk_hou2"); h[13] = H("f03sub02c4_Instance"); h[14] = H("f03sub02d4_Instance"); h[15] = H("cylinder_broken"); h[16] = H("f03bk_hou2"); h[17] = H("f03sub02c5_Instance"); h[18] = H("f03sub02d5_Instance"); h[19] = H("cylinder_broken"); h[20] = H("f03bk_hou2"); h[21] = H("f03sub02c6_Instance"); h[22] = H("f03sub02d6_Instance"); h[23] = H("cylinder_broken"); h[24] = H("f03bk_hou2"); h[25] = H("f03sub02c7_Instance"); h[26] = H("f03sub02d7_Instance"); h[27] = H("cylinder_broken"); h[28] = H("f03bk_hou2"); h[29] = H("f03sub02c8_Instance"); h[30] = H("f03sub02d8_Instance"); h[31] = H("cylinder_broken"); h[32] = H("f23bk_08"); h[33] = H("f23sub05_09_c1_1"); h[34] = H("f23sub05_15_c1_1"); h[35] = H("cylinder_broken_02"); h[36] = H("f23bk_08"); h[37] = H("f23sub05_09_c1_2"); h[38] = H("f23sub05_15_c1_2"); h[39] = H("cylinder_broken_02"); h[40] = H("f23bk_09"); h[41] = H("f23sub05_09_f1_1"); h[42] = H("f23sub05_15_f1_1"); h[43] = H("cylinder_broken_02"); h[44] = H("f23bk_09"); h[45] = H("f23sub05_09_f1_2"); h[46] = H("f23sub05_15_f1_2"); h[47] = H("cylinder_broken_02"); }
V4 vv; Cl cl; Al al;
