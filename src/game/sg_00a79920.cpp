#include "wkc2.h"
struct T_00a79920 { int m; double a, b; }; extern const T_00a79920 t[5];
double f_00a79920(int m) { double r = 0.0; for (int i = 0; i < 5; i++) if ((m & t[i].m) != 0) r = t[i].a / t[i].b; return r; }
// as ._Z10f_00a79920i 00a79920
