#include "wkc2.h"
static char pad_000fdce8[1388]; extern "C" { static char* __attribute__((used)) stub_anchor_000fdce8() { return pad_000fdce8; } }
static u32 cnt; struct V { int a; int b, c, d; }; struct S { char p[856012]; void* q; }; extern "C" u8 fn_00124804(void*, u32, u32, u64, u64, u64, int, int);
extern "C" u8 fn_000fdce8(S* s, const V* v, u64 a, u64 b, u64 c) { return fn_00124804(s->q, cnt++, v->a, a, b, c, 2, v->d); }
