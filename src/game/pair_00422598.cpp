#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };  struct unk_00422598_gmc74; struct unk_00422598_gmc74_0; 
struct unk_00422598_gmc74 { unk_00422598_gmc74_0* f_0; }; struct unk_00422598_gmc74_0 { u32 f_0; char pad_4[12]; void* f_10; u32 f_14; u32 f_18; void* f_1c; char pad_20[28]; u32 f_3c; u32 f_40; }; extern unk_00422598_gmc74 g_00422598_0;
extern "C" {
void* fn_0037a39c(void*, int); int fn_00041b4c(S*); void* fn_00031c3c(u32, u32, int, int); void* fn_00bc2f30(u32, int, u32);

extern "C" int fn_00422598(S* s) { char* t0; int t1; int t2; char* t3; unk_00422598_gmc74_0* v0; unk_00422598_gmc74_0* v1; int v5; int v8;   switch ((int)(int(g_00422598_0.f_0->f_0))) { case 0:  v8 = (int)(1);  break; default:  t0 = (char*)(fn_0037a39c((void*)(g_00422598_0.f_0->f_0), 0)); t1 = (int)(fn_00041b4c(s)); t2 = (int)(fn_00041b4c((S*)((char*)s + 8))); t3 = (char*)(fn_00031c3c((u32)(t0), (u32)((t1 * 12) + (t2 << 3)), 16, 0)); ((unk_00422598_gmc74_0*)(g_00422598_0.f_0))->f_10 = t3; ((unk_00422598_gmc74_0*)(g_00422598_0.f_0))->f_14 = 0; ((unk_00422598_gmc74_0*)(g_00422598_0.f_0))->f_18 = 0; if (t3 != 0) { fn_00bc2f30((u32)(t3), 0, (u32)((t1 * 12) + (t2 << 3))); v1 = (unk_00422598_gmc74_0*)(g_00422598_0.f_0); v1->f_1c = (char*)t3 + (t1 * 12); v1->f_14 = t1; v1->f_40 = 0; g_00422598_0.f_0->f_3c = 2; v5 = (int)(1);} else { v5 = (int)(0); } v8 = (int)(v5);  break; } return v8;   }
}
