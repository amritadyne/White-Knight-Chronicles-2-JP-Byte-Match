#include "wkc2.h"
typedef __builtin_va_list va_list; extern void (*g_014324b4_)(const char*); extern "C" int fn_01056944(char*, const char*, va_list);
void f_00ab5b60(const char* s, ...) { char b[1024]; va_list v; __builtin_va_start(v, s); fn_01056944(b, s, v); __builtin_va_end(v); g_014324b4_(b); }
// as ._Z10f_00ab5b60PKcz 00ab5b60
