#include "wkc2.h"
extern "C" { int fn_00ab5ce4(int, const char*, char*); int fn_00bcb570(const char*, int, int); void fn_00ab5b60(const char*, ...); } extern int g_0141c3d0_[];
int f(int a, const char* k, int* o, int d) { char b[16]; if (fn_00ab5ce4(a, k, b) == 0) *o = d; else { *o = fn_00bcb570(b, 0, 10); if (g_0141c3d0_[0] & 4) fn_00ab5b60("sgsfile : %s=%d\n", k, *o); } return *o; }
// as ._Z1fiPKcPii 00ab5df0
