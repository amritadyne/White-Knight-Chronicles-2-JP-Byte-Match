extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Ky_00b691ec { u32 n; void* p; };
struct N_00b691ec { u32 a, b; Ky_00b691ec k; };
static inline bool e8(const u8* x, const u8* y, u32 n) { for (; n; n--, x++, y++) if (*x != *y) return false; return true; }
static inline bool e64(const u64* x, const u64* y, u32 n) { for (; n; n--, x++, y++) if (*x != *y) return false; return true; }
static inline bool eq(const Ky_00b691ec* a, const Ky_00b691ec* b) { if (a->n != b->n) return false; u32 r = a->n & 7; u32 m = a->n >> 3; const u8* x = (const u8*)a->p + m * 8; const u8* y = (const u8*)b->p + m * 8; return e8(x, y, r) && e64((const u64*)a->p, (const u64*)b->p, m); }
N_00b691ec* f_00b691ec(N_00b691ec* n, const Ky_00b691ec* k) { return eq(&n->k, k) ? n : 0; }
// as ._Z10f_00b691ecP10N_00b691ecPK11Ky_00b691ec 00b691ec
