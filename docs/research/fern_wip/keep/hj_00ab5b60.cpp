#include "wkc2.h"
typedef __builtin_va_list va_list; struct Io { virtual void v0(const char*); }; extern Io g_014324b4_; extern "C" int fn_01056944(char*, const char*, va_list);
void f(const char* s, ...) { char b[1024]; va_list v; __builtin_va_start(v, s); fn_01056944(b, s, v); __builtin_va_end(v); (&g_014324b4_)->v0(b); }
// as ._Z1fPKcz 00ab5b60
