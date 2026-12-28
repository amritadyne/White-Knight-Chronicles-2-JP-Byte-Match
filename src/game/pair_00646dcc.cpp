#include "wkc2.h"
typedef bool FLT;
struct WW; struct W { char z[404]; void* v; }; struct S; struct S3; struct unk_00646dcc_a3; struct S { char z0[36]; u32 a36; char z40[2]; u16 a42; char z44[80]; u32 a124; u32 a128; char z132[14]; u16 a146; char z148[1]; FLT a149; FLT a150; FLT a151; }; struct S3 { char z0[4]; u32 a4; };
struct unk_00646dcc_a3 { char pad_0[4]; u32 f_4; }; 
extern "C" {
int fn_005f237c(u32, u32, int);
extern "C" static int __attribute__((noinline)) stub_00646ae0(S* p0, u32 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" int fn_00646dcc(S* s, int a1, void* a2, S3* a3) {  if (s->a149 != 0) { s->a146 = (u16)(u16(s->a42)); fn_005f237c((u32)(s->a36), (u32)(a3->a4), (int)(s->a124)); } else { fn_005f237c((u32)(s->a36), (u32)(a3->a4), (int)(s->a128)); } s->a149 = (u8)(0); s->a151 = (u8)(0); s->a150 = (u8)(0); stub_00646ae0(s, (u32)(a2)); return 1;  }
}
