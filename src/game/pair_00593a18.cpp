#include "wkc2.h"
template<class T, int O> struct FO { char z[O]; T f; };
#define FLD(T, p, o) (((FO<T, o>*)(p))->f)
struct WW; typedef int LT; struct W { char z[404]; void* v; }; struct S; struct S1; struct unk_00593a18_a1; struct S { u8 a0; char z1[3]; u32 a4; char z8[40]; u32 a48; }; struct S1 { u8 a0; char z1[3]; u32 a4; char z8[40]; u32 a48; };
struct unk_00593a18_a1 { u8 f_0; char pad_1[3]; u32 f_4; char pad_8[40]; u32 f_30; }; 
extern "C" {


extern "C" void fn_00593a18(S* s, S1* a1) { u32 v1; u32 v4; u32 v10; u32 v15;   v1 = ((a1->a4 << 24) | ((a1->a4 << 8) & 0xff0000)) | (((a1->a4 >> 8) & 0xff00) | (a1->a4 >> 24)); int he3_ = a1->a0; s->a0 = u8(he3_); s->a4 = v1; for (v4 = 0; v4 < 40; v4++) { FLD(u8, (char*)s + v4, 8) = u8(FLD(u8, (char*)a1 + v4, 8)); } u32 h_ = (u32)(a1->a48); s->a48 = ((h_ << 24) | ((h_ << 8) & 0xff0000)) | (((h_ >> 8) & 0xff00) | (h_ >> 24)); for (v10 = 0; v10 < 32; v10++) { FLD(u16, (char*)s + v10 * 2, 52) = u16(((FLD(u16, (char*)a1 + v10 * 2, 52)) << 8) | ((FLD(u16, (char*)a1 + v10 * 2, 52)) >> 8)); } for (v15 = 0; v15 < 8; v15++) { FLD(u8, (char*)s + v15, 116) = u8(FLD(u8, (char*)a1 + v15, 116)); }   }
}
