#include "wkc2.h"
struct T { int m; double a, b; }; extern const T t[5];
double f(int m) { double r = 0.0; for (int i = 0; i < 5; i++) if ((m & t[i].m) != 0) r = t[i].a / t[i].b; return r; }
// as ._Z1fi 00a79920
