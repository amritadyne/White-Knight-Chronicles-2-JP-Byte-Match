#include "wkc2.h"
int f_00a2e5f0(u8* d, const u8* s, u32 n) { for (u32 i = 0; i * 8 < n; i += 4) { const u8* a = s + i; u8* q = d + i; q[0] = *(const u32*)a; q[1] = a[2]; q[2] = a[1]; q[3] = a[0]; } return 0; }
// as ._Z10f_00a2e5f0PhPKhj 00a2e5f0
