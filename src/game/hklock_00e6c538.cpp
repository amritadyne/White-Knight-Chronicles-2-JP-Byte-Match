extern "C" void stub_any();
#include "wkc2.h"
template <class T_00e6c538> struct Ar_00e6c538 { T_00e6c538* d; int n; int cap; T_00e6c538& operator[](int i) { return d[i]; } };
struct E_00e6c538 { int z[5]; u32 k; };
struct El_00e6c538 { int q; E_00e6c538* e; };
struct Lt_00e6c538 { bool operator()(const El_00e6c538& a, const El_00e6c538& b) const { return a.e->k < b.e->k; } };
extern "C" __attribute__((noinline)) void stub_00e6be80(El_00e6c538*, int, int, Lt_00e6c538);
static inline void qs(El_00e6c538* p, int d, int h, Lt_00e6c538 lt) { for (;;) { int i = h; int j = d; El_00e6c538 s = p[(d + h) >> 1]; do { while (lt(p[j], s)) j++; while (lt(s, p[i])) i--; if (i >= j) { if (i != j) { El_00e6c538 x = p[i]; p[i] = p[j]; p[j] = x; } i--; j++; } } while (j <= i); if (d < i) stub_00e6be80(p, d, i, lt); if (j < h) { d = j; } else break; } }
static inline void srt(El_00e6c538* p, int n, Lt_00e6c538 lt) { if (n > 1) qs(p, 0, n - 1, lt); }
struct T_00e6c538 { int z[84]; Ar_00e6c538<El_00e6c538> a; u8 c; };
extern "C" void fn_00e6c538(T_00e6c538* t) { u8& c = t->c; if (c) { Ar_00e6c538<El_00e6c538>& a = t->a; srt(a.d, a.n, Lt_00e6c538()); c = 0; } }
// as .fn_00e6c538 00e6c538
