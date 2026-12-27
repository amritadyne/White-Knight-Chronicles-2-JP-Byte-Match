#include "wkc2.h"
#include "wkc2.h"
static char pad_000fde80[1388]; extern "C" { static char* __attribute__((used)) stub_anchor_000fde80() { return pad_000fde80; } }
static u32 cnt; struct U { char z[22124]; int x; }; struct K { char z[21216]; U u; }; struct S { char p[856012]; K* k; }; extern "C" u8 fn_000f7118(U*, u32, u32, int, void*, void*, void*, void*, u64);
extern "C" u8 fn_000fde80(S* s, u8 b, void* c, void* d, void* e, void* f, u64 g) { K* k = s->k; return fn_000f7118(&k->u, cnt++, b ? -1 : 0, k->u.x, c, d, e, f, g); }
