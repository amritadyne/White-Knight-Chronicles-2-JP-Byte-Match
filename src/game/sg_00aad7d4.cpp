#include "wkc2.h"
typedef __builtin_va_list va_list;
extern "C" { int fn_01056944(char*, const char*, va_list); void fn_00ab5b60(const char*, ...); } extern int g_0141c3d0_[]; extern const char* const g_01354990_[];
void f_00aad7d4(const char* s, ...) { char b[1024]; va_list v; __builtin_va_start(v, s); fn_01056944(b, s, v); if (g_0141c3d0_[0] & 8) fn_00ab5b60("%s *** %s", g_01354990_[0], b); }
// as ._Z10f_00aad7d4PKcz 00aad7d4
