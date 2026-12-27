#include "wkc2.h"
struct Ky { u32 n; void* p; };
struct N { u32 a, b; Ky k; };
static inline bool e8(const u8* x, const u8* y, u32 n) { for (; n; n--, x++, y++) if (*x != *y) return false; return true; }
static inline bool e64(const u64* x, const u64* y, u32 n) { for (; n; n--, x++, y++) if (*x != *y) return false; return true; }
static inline bool eq(const Ky* a, const Ky* b) { if (a->n != b->n) return false; u32 r = a->n & 7; u32 m = a->n >> 3; const u8* x = (const u8*)a->p + m * 8; const u8* y = (const u8*)b->p + m * 8; return e8(x, y, r) && e64((const u64*)a->p, (const u64*)b->p, m); }
struct Vv { int z; u32 n; N** p; }; struct Oo { u32 z[4]; Vv v; };
int f(Oo* o, const Ky* k) { Vv* v = &o->v; u32 n = v->n; u32 i; for (i = 0; i < n; i++) if (eq(&v->p[i]->k, k)) goto e; i = -1; e: return i; }
// as ._Z1fP2OoPK2Ky 00b0af38
