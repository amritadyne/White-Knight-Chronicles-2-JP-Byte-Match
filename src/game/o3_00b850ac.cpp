extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern const u32 tb[128] __asm__("lbl_tb"); extern const u32 tb2[2][64] __asm__("lbl_tb");
int f_00b850ac(u32 s, u8* d) { for (u32 y = 0; ; ) { u32 q = s; const u32* t = tb + (y & 1) * 64; for (int x = 0; x < 16; x++) { u32 a = t[0], b = t[1], c = t[2], e = t[3]; d[a] = *(u8*)(q + 0); d[b] = *(u8*)(q + 1); d[c] = *(u8*)(q + 2); d[e] = *(u8*)(q + 3); t += 4; q += 4; }  s = q; if (++y == 4) break; d += 64; } return 0; }
// as ._Z10f_00b850acjPh 00b850ac
