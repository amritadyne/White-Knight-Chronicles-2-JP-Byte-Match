#include "wkc2.h"
typedef u8 FLT;
struct WW; typedef u32 LT; struct W { char z[404]; void* v; }; struct S; struct S2; struct unk_001ffc78_a2; struct S { char z0[192]; FLT a192; }; struct S2 { u32 a0; };
struct unk_001ffc78_a2 { u32 f_0; }; 
extern "C" {
int fn_00be8a08(u32);

extern "C" int fn_001ffc78(S* s, int a1, S2* a2) { int t0; u8 v0; int v9; LT v12; char* v13; if (s->a192 != 0) { v0 = (u8)(u8(s->a192)); v12 = (int)(0); v13 = (char*)((char*)s + 96); for (;;) { t0 = (int)(fn_00be8a08((u32)(v13))); if ((t0 & 0xff) != 0) { if ((FIELD(u32, FIELD(u32, FIELD(u32, v13, 0), 0), 12)) == a1) { if (a2 == 0) { return 1; } a2->a0 = v12; return 1; } } v9 = (int)((char*)(v0 + -1) + 1); v12 = (int)(v12 + 1); v13 = (char*)((char*)v13 + 4); if (v9 == v12) { break; } } } return 0; }
}
