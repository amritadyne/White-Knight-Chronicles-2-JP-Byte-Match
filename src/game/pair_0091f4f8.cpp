#include "wkc2.h"

extern "C" { void fn_00bc8090(void*); struct unk_0091f4f8_a0 { char pad_0[40]; u8 f_28; char pad_29[1535]; u32 f_628; };
extern "C" void fn_0091f4f8(unk_0091f4f8_a0* a0) { void* v0; int v1; v0 = (void*)((&a0->f_28)); if ((u32)(a0->f_628) <= (u32)(4)) { v1 = (int)(a0->f_628); } else { v1 = (int)(5); } fn_00bc8090((void*)((&a0->f_28))); ((u16*)v0)[31] = (u16)(a0->f_628); ((u16*)v0)[29] = (u16)(v1); ((bool*)v0)[72] = true; } }
