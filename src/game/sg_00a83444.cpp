#include "wkc2.h"
typedef long long s64; extern int g_011bd118_[];
int f_00a83444(short* a, int i) { unsigned short* p = (unsigned short*)a; if (i >= 38 && i <= 61) return a[i]; if (((((s64)p[5] << 32) | (p[4] << 16) | p[3]) >> i) & 1) return a[i]; return g_011bd118_[i]; }
// as ._Z10f_00a83444Psi 00a83444
