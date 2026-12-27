extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#include "wkc2.h"
#include <altivec.h>
extern "C" void* fn_00bc8580(void*, const void*, unsigned long);
void f_00b89410(void* d, const void* s, u32 n) { u32 a = (u32)s, b = (u32)d; if (((u32)a & 15) == 0 && ((u32)b & 15) == 0 && (n & 15) == 0) { for (int i = 0; i < (int)(n >> 4); i++) ((vector unsigned char*)b)[i] = ((const vector unsigned char*)a)[i]; } else if (((u32)a & 7) == 0 && ((u32)b & 7) == 0 && (n & 7) == 0) { for (int i = 0; i < (int)(n >> 3); i++) ((u64*)b)[i] = ((const u64*)a)[i]; } else if (((u32)a & 3) == 0 && ((u32)b & 3) == 0 && (n & 3) == 0) { for (int i = 0; i < (int)(n >> 2); i++) ((u32*)b)[i] = ((const u32*)a)[i]; } else fn_00bc8580(d, s, n); }
// as ._Z10f_00b89410PvPKvj 00b89410
