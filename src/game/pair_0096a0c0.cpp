#include "wkc2.h"
extern "C" struct S { u32 z[3]; void* al; char* b; }; extern "C" { char* fn_00bccc50(void*, u32, int); void fn_00bc87a0(char*, const char*); int fn_0096a0c0(S* s, const char* n) { void* a = s->al; if (!n || !a) return 0; char* b = s->b; if (!b) { b = fn_00bccc50(a, 32, 1); s->b = b; if (!b) return 0; } __builtin_memset(b, 0, 32); fn_00bc87a0(s->b, n); return 1; } }
