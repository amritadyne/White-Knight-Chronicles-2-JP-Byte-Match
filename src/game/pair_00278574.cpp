#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };  struct unk_00278574_gm3ab8; 
struct unk_00278574_gm3ab8 { u32 f_0; }; extern unk_00278574_gm3ab8 g_00278574_0;
extern "C" {
void fn_00bc6180(void*, S*); int fn_00bc60e0(void*); void* fn_002771a0(void*); int fn_00bc60f0(void*, int); int fn_00bc6190(void*); int fn_00bc61d0(void*, u8); int fn_002722b8(u32, u16, u8); int fn_00bc61f0();

extern "C" int fn_00278574(S* s) { int t1; char* t2; int t3; u16 v0; u32 v1; char l[8] __attribute__((aligned(8))); fn_00bc6180((void*)(&l), s); t1 = (int)(fn_00bc60e0((void*)(&l))); if (t1 > 1) { t2 = (char*)(fn_002771a0((void*)(&l))); if (t2 != 0) { v0 = (u16)(u16(FIELD(u16, t2, 12))); v1 = (u32)(u32(g_00278574_0.f_0)); t3 = (int)(fn_00bc60f0((void*)(&l), 1)); if (t3 == 4) { return (int)((fn_00bc61d0((void*)(&l), u8(fn_002722b8((u32)(v1 + 30480), u16(v0), u8(fn_00bc60f0((void*)(&l), 2))))))); } return (int)((fn_00bc6190((void*)(&l)))); } } return (int)((fn_00bc61f0())); }
}
