#include "wkc2.h"
template<class T, int O> struct FO { char z[O]; T f; };
#define FLD(T, p, o) (((FO<T, o>*)(p))->f)

struct TP;
extern "C" { void fn_00c1c878(void*); struct unk_002de46c_a0 { void* f_0; char pad_4[12]; u8 f_10; char pad_11[43055]; u32 f_a840; u8 f_a844; char pad_a845[127]; float f_a8c4; bool f_a8c8; bool f_a8c9; }; extern char g_002de46c_0[];
extern "C" void fn_002de46c(unk_002de46c_a0* a0) { int v0; TP* v2;   a0->f_0 = (void*)(g_002de46c_0); fn_00c1c878((void*)((&a0->f_10))); a0->f_a840 = (u32)(0); v2 = (TP*)((&a0->f_a844)); for (v0 = 0; v0 < 8; v0++) { FIELD(u32, (char*)v2 + 8, 0) = (u32)(0); FLD(u32, (char*)v2 + 8, 4) = (u32)(0); v2 = (TP*)((char*)v2 + 16); } a0->f_a8c4 = 300.0f; a0->f_a8c8 = (u8)(0); a0->f_a8c9 = (u8)(0);   } }
