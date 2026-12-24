extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Ky { u32 n; void* p; };
struct N { u32 a, b; Ky k; };
static inline bool e8(const u8* x, const u8* y, u32 n) { for (; n; n--, x++, y++) if (*x != *y) return false; return true; }
static inline bool e64(const u64* x, const u64* y, u32 n) { for (; n; n--, x++, y++) if (*x != *y) return false; return true; }
static inline bool eq(const Ky* a, const Ky* b) { if (a->n != b->n) return false; u32 r = a->n & 7; u32 m = a->n >> 3; const u8* x = (const u8*)a->p + m * 8; const u8* y = (const u8*)b->p + m * 8; return e8(x, y, r) && e64((const u64*)a->p, (const u64*)b->p, m); }
N* f(N* n, const Ky* k) { return eq(&n->k, k) ? n : 0; }
// as ._Z1fP1NPK2Ky 00b691ec
