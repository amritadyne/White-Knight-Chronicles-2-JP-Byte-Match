#include "wkc2.h"
typedef __builtin_va_list va_list;
extern int g_014350e8[];
extern "C" { void fn_00b976b0(void*); void fn_00b97634(void*); int fn_00b98c88(int, int, int); int fn_00b99124(int (*)(int, int, int), void*, const u16*, va_list); }
extern "C" int fn_00b98bf8(const u16* f, ...) { va_list ap; __builtin_va_start(ap, f); fn_00b976b0(&g_014350e8[0]); int r = fn_00b99124(&fn_00b98c88, &g_014350e8[0], f, ap); __builtin_va_end(ap); fn_00b97634(&g_014350e8[0]); return r; }
// as .fn_00b98bf8 00b98bf8
