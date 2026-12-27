#include "wkc2.h"
int f_00aa4e1c(int k, int c, int x, int r, int m, int n) { if (n < 0) return n; switch (k) { case 3: return n / 28 * (c * 16); case 5: return n / 6 * (c * 4); case 6: if (m) { n = r * ((n - 256) / 1536); if (n < 0) n = 0; return n; } return (n + 1535) / 1536 * r; case 16: case 17: return n * (c * 4); default: return n * (c * 2); } }
// as ._Z10f_00aa4e1ciiiiii 00aa4e1c
