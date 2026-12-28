#include "wkc2.h"
template<class T, int O> struct FO { char z[O]; T f; };
#define FLD(T, p, o) (((FO<T, o>*)(p))->f)

extern "C" { int fn_00bc5a30(void*, void*, float); struct unk_001ab38c_a2_8; struct unk_001ab38c_a2_8_0; struct unk_001ab38c_a2_8 { unk_001ab38c_a2_8_0* f_0; }; struct unk_001ab38c_a2_8_0 { char pad_0[26]; u16 f_1a; }; struct unk_001ab38c_a2 { u32 f_0; float f_4; unk_001ab38c_a2_8* f_8; };
extern "C" int fn_001ab38c(float f0, int a1, unk_001ab38c_a2* a2) { int t0; int v1; int v3; int v5;  if ((u32)(a2) != (u32)(0)) { switch ((int)((int)(a2->f_0))) { case 0:  v3 = (int)(0);  break; default:  if ((int)((int)(FIELD(u32, FLD(u32, a2->f_0 + 4, 4), 0)) + (int)(FIELD(u32, a2->f_0 + 4, 0))) != (int)(0)) { t0 = fn_00bc5a30((void*)((int)(FIELD(u32, FLD(u32, a2->f_0 + 4, 4), 0)) + (int)(FIELD(u32, a2->f_0 + 4, 0))), (void*)((char*)a2->f_8->f_0 + (int)(a2->f_8->f_0->f_1a)), (float)(f0 * a2->f_4)); v1 = (int)(1); } else { v1 = (int)(0); } v3 = (int)(v1);  break; } v5 = (int)(v3); } else { v5 = (int)(0); } return (int)(v5);  } }
