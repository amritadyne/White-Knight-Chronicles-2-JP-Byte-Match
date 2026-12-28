#include "wkc2.h"
template<class T, int O> struct FO { char z[O]; T f; };
#define FLD(T, p, o) (((FO<T, o>*)(p))->f)

extern "C" { void fn_00127464(void*, void*, int, int, int); struct unk_0010309c_gm69ac; struct unk_0010309c_gm69ac_0; struct unk_0010309c_gm69ac { unk_0010309c_gm69ac_0* f_0; }; struct unk_0010309c_gm69ac_0 { char pad_0[132]; u32 f_84; }; extern unk_0010309c_gm69ac g_0010309c_0;
extern "C" void fn_0010309c(vector float q0, vector float q1, vector float q2, vector float q3, vector float q4, vector float q5, vector float q6, vector float q7, vector float q8, vector float q9, vector float q10, vector float q11) { void* v0; u32 v1; int v13;  if ((int)((&g_0010309c_0)->f_0->f_84) != (int)(0)) { switch ((int)((int)((&g_0010309c_0)->f_0->f_84 + 2376))) { case 0:  break; default:  if (__builtin_expect(((int)(FLD(u32, (&g_0010309c_0)->f_0->f_84 + 2376, 2560)) != (int)(0)) != 0, 1)) { v0 = (void*)((&g_0010309c_0)->f_0->f_84 + 2376); v1 = (u32)(FLD(u32, (&g_0010309c_0)->f_0->f_84 + 2376, 2560)); v13 = (int)(0); do { fn_00127464((void*)(v0), (void*)(v13), (int)(2), (int)(0), (int)(0)); v13 = (int)(v13 + 1); } while ((int)(v13) != (int)(v1)); }  break; } }  } }
