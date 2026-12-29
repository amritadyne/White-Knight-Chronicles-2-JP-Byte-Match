#include "wkc2.h"
extern "C" void* fn_00bc2ef0(void*, const void*, u32);
extern "C" void* fn_00bc2f30(void*, int, u32);
struct S { u32 k0; char* k4; u16 k8, k10, k12, k14; u32* k16; u16 k20, k22; u16* k24; };
extern "C" int fn_003e8e44(S* s, u16 id) { if (s->k22 == 0) return -1; if (id == 0xffff) return -2; for (int i = 0; i < s->k22; i++) { u16* p = &s->k24[i]; if (*p == id) { if (s->k8 - 1 != i) fn_00bc2ef0(p, &s->k24[i + 1], (s->k8 - i) * 2); s->k24[s->k8 - 1] = 0xffff; fn_00bc2f30(s->k4 + id * s->k12, 0, s->k12); s->k16[id >> 5] ^= 1 << (((id & 31) ^ 31)); s->k22--; return 0; } } return -10; }
