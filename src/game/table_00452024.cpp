#include "wkc2.h"
struct H; struct Q; struct I { u32 a, b, c; }; struct N { int state; char p[100]; Q* on; char q[60]; Q* res; char r[120]; I* list; int n; int k; inline void set(int c) { state = 22; n = c; k = 0; } }; extern N* M;
extern "C" { H* fn_0037a39c(Q*, int); int fn_00041b4c(void*); void* fn_00031c3c(H*, u32, int, int); void* fn_00bc2f30(void*, int, u32); }
static inline void* alloc2(H* h, u32 s) { if (!s) return 0; return fn_00031c3c(h, s, 16, 0); }
static inline void* alloc(H* h, u32 s) { if (!s) return 0; void* p = fn_00031c3c(h, s, 16, 0); fn_00bc2f30(p, 0, s); return p; }
extern "C" bool fn_00452024(void* a) { if (!M->on) return 0; H* h = fn_0037a39c(M->res, 0); if (!h) return 0; int n = fn_00041b4c(a); u32 s = n * sizeof(I); if (!s) M->list = 0; else { M->list = (I*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(M->list, 0, s); } M->n = n; M->k = 0; M->state = 22; return 1; }
