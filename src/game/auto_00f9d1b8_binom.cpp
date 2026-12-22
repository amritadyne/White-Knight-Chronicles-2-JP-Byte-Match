#include "wkc2.h"

extern "C" {

extern int g_00f9d218_0[];
inline int fact(int n) {
    if (n <= 0) return 1;
    if (n <= 10) return g_00f9d218_0[n];
    int r = 3628800;
    for (int i = 11; i <= n; i++) r *= i;
    return r;
}
int fn_00f9d218(int a0, int a1) { return fact(a0) / (fact(a1) * fact(a0 - a1)); }

}
