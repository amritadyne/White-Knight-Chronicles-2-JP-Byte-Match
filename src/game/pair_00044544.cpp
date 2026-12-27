#include "wkc2.h"
static inline bool id(bool b) { return b; }
static inline int no(bool b) { return b ? 0 : 1; }
#define NO(x) (id(x) ? 0 : 1)
extern "C" struct G { char p[96]; void* h; }; extern "C" { extern G* g_014a54b8; void* fn_0008a37c(void*, u32); } struct S { char p[20]; u32 a : 29, b : 3; }; extern "C" void* fn_00044544(S* s) { void* h = g_014a54b8->h; if (!s) return 0; return fn_0008a37c(h, !id(s->b != 0) ? 5 : 0); }
