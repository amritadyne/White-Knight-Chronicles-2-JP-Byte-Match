#include "wkc2.h"
extern "C" { extern void* g_013569c8[]; void* fn_00bc2f30(void*, int, u32) throw(); }
struct B; extern "C" void fn_000bf800(B*); struct B { void** vt; char p[264]; B() __asm__("fn_000bf7c0"); ~B() __asm__("fn_000bf80c"); }; struct Md : B { void* self; Md() { vt = g_013569c8; self = this; } ~Md() { vt = g_013569c8; fn_000bf800(this); } };

struct X1 { char p[160]; X1() __asm__("fn_00032810"); ~X1() __asm__("fn_00032978"); }; struct Y { char p[56]; Y() __asm__("fn_0013ab0c"); ~Y() __asm__("fn_0013ab14"); }; struct CL { union { struct { u32 k0, k4, k8; u32 k12; }; u32 zv_[4]; }; void clr() { k0 = 0; k4 = 0; k8 = 0; k12 = 0; } }; struct Z { u32 a, b; Y y; };
struct D_001394d8 { Md m; X1 x; u32 k432, k436; u32 k440; u8 b444, b445, b446, b447; X1 y; u32 k608, k612, k616; char q2[16]; char c636[34800]; char c35436[1260]; Z z[768]; u64 k312; u64 k320; char q4[72]; char c85936[384]; u32 k784; u8 b788; char q5[67]; u32 k856, k860; CL e; D_001394d8(); };
D_001394d8::D_001394d8() : k440(0), b444(0), b445(0) { k612 = 0; k320 = 0; k784 = 0; b788 = 0; k856 = 0; k860 = 0; k616 = 0; k432 = 0; k608 = 0; b446 = 0; fn_00bc2f30(c636, 0, 34800); fn_00bc2f30(c35436, 0, 1260); fn_00bc2f30(c85936, 0, 384); fn_00bc2f30(z, 0, 49152); e.clr(); }
