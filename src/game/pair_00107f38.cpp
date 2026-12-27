#include "wkc2.h"
#include "wkc2.h"
static char pad_00107f38[1388]; extern "C" { static char* __attribute__((used)) stub_anchor_00107f38() { return pad_00107f38; } }
static u32 cnt; struct U { char z[22124]; int x; }; struct K { char z[21216]; U u; }; struct S { char p[856012]; K* k; }; extern "C" u8 fn_000f8f90(U*, u32, u32, int, u32, void*, void*, void*, u64);
extern "C" u8 fn_00107f38(S* s, u32 a, void* b, void* c, void* d, u64 e) { K* k = s->k; return fn_000f8f90(&k->u, cnt++, 0, k->u.x, a, b, c, d, e); }
