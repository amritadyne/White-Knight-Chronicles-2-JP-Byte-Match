extern "C" void stub_any();
#include "wkc2.h"
extern "C" void* fn_00bc8580(void*, const void*, u32);
struct H_00b5cd30 { int x[3]; int n; }; struct T_00b5cd30 { int x[10]; char* b; u32 cap; u32 cur; int y; H_00b5cd30* h; char* al(u32 n) { u32 q = cur + n; if (cap > q) { char* r = b + cur; cur = q; return r; } return 0; } };
struct R_00b5cd30 { short a; short n; int d[1]; };
void f_00b5cd30(T_00b5cd30* t, short id, void* s, u32 n) { R_00b5cd30* r = (R_00b5cd30*)t->al(8); r->a = id; r->n = n; t->h->n++; fn_00bc8580(r->d, s, n); }
// as ._Z10f_00b5cd30P10T_00b5cd30sPvj 00b5cd30
