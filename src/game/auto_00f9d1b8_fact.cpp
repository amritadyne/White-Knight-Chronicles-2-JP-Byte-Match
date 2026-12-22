#include "wkc2.h"

extern "C" {

extern int g_00f9d1b8_0[];
inline int fact(int n) {
    if (n <= 0) return 1;
    if (n <= 10) return g_00f9d1b8_0[n];
    int r = 3628800;
    for (int i = 11; i <= n; i++) r *= i;
    return r;
}
int fn_00f9d1b8(int a0) { return fact(a0); }

}
