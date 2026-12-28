#include "wkc2.h"
typedef bool FLT;
struct WW; struct W { char z[404]; void* v; }; struct S; struct S3; struct unk_00647010_a3; struct S { char z0[36]; u32 a36; u16 a40; char z42[82]; u32 a124; u32 a128; u16 a132; char z134[26]; u16 a160; char z162[1]; FLT a163; FLT a164; FLT a165; }; struct S3 { char z0[4]; u32 a4; };
struct unk_00647010_a3 { char pad_0[4]; u32 f_4; }; 
extern "C" {
int fn_005f242c(u32, u32, int);
extern "C" static int __attribute__((noinline)) stub_00646bb4(S* p0, u32 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" int fn_00647010(S* s, int a1, void* a2, S3* a3) {  if (s->a163 != 0) { s->a160 = (u16)(u16(s->a40 + s->a132)); fn_005f242c((u32)(s->a36), (u32)(a3->a4), (int)(s->a124)); } else { fn_005f242c((u32)(s->a36), (u32)(a3->a4), (int)(s->a128)); } s->a163 = (u8)(0); s->a165 = (u8)(0); s->a164 = (u8)(0); stub_00646bb4(s, (u32)(a2)); return 1;  }
}
