// flags: -O2
#include "wkc2.h"
extern "C" void stub_any();
struct Ky { u32 n; float* p; };
struct N { const u32 a, b; Ky k; };
struct V { s8 c; int* n; N** p; };
struct O { u32 z[4]; V v; };
static inline bool e8(const u8* x, u8* y, u32 n) { for (; n; n--, ++x, y++) if (*x != *y) return false; return true; }
static inline bool e64(const u64* x, const u64* y, u32 n) { for (; n; n--, ++x, ++y) if (*x != *y) return false; return true; }
static inline bool eq(const Ky* a, const Ky*& b) { if (a->n != b->n) return false; u32 m = a->n >> 3; const u8* x = (const u8*)a->p + 8 * m; const u8* y = (const u8*)b->p + 8 * m; return e8(x, y, (7 & a->n)) && e64((const u64*)a->p, (const u64*)b->p, m); }
static inline int fnd(V* v, const Ky*& k) { u32 i; for (i = 0; i < v->n; ++i) if (eq(&v->p[i]->k, k)) goto e; i = -1; e: return i; }
u32 f(O* o, const Ky* k) { return fnd(&o->v, k); }
// as ._Z1fP1OPK2Ky 00b0af38
