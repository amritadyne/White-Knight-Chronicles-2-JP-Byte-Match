#include "wkc2.h"
struct S { void* p; }; extern "C" void fn_00bc2ee0(void*, const void*, u32); extern "C" void fn_0008bb54(void*, void*, void*, void*, int, int);
extern "C" float fn_00010d68(S* s, const void* o, int n) { char b[1024]; float r; int k; fn_00bc2ee0(b, o, n); b[n] = 0; fn_0008bb54(s->p, b, &r, &k, 1, 0); return r; }
