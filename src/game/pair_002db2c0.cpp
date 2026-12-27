#include "wkc2.h"
extern "C" {
struct pa { u32 f_0; }; struct pb { pa* f_0; }; struct unk_002db2c0_a0 { pb* f_0; u32 f_4; };
extern "C" u64 fn_002db2c0(unk_002db2c0_a0* a0, int a1, int a2, int a3) {
    u32 b = a0->f_4 + a0->f_0->f_0->f_0;  u32* h = (u32*)(b + ((u32*)b)[4]);
    int x = a1 * h[4] + ((u32*)b)[5];
    u32 y = (u32)b + a2 * h[3]; u32 z = (u32)b + a3 * h[0];
    u32 p = ((u32*)(x + b))[1];
    u32 q = ((u32*)(y + p))[2]; u32 w = *(u32*)(b + q); z += w; return *(u64*)z;
}
}
