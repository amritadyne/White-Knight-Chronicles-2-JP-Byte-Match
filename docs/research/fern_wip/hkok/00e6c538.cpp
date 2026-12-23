extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct E { int z[5]; u32 k; };
struct El { int q; E* e; };
struct Lt { bool operator()(const El& a, const El& b) const { return a.e->k < b.e->k; } };
extern "C" __attribute__((noinline)) void stub_00e6be80(El*, int, int, Lt);
static inline void qs(El* p, int d, int h, Lt lt) { for (;;) { int i = h; int j = d; El s = p[(d + h) >> 1]; do { while (lt(p[j], s)) j++; while (lt(s, p[i])) i--; if (i >= j) { if (i != j) { El x = p[i]; p[i] = p[j]; p[j] = x; } i--; j++; } } while (j <= i); if (d < i) stub_00e6be80(p, d, i, lt); if (j < h) { d = j; } else break; } }
static inline void srt(El* p, int n, Lt lt) { if (n > 1) qs(p, 0, n - 1, lt); }
struct T { int z[84]; Ar<El> a; u8 c; };
extern "C" void fn_00e6c538(T* t) { u8& c = t->c; if (c) { Ar<El>& a = t->a; srt(a.d, a.n, Lt()); c = 0; } }
// as .fn_00e6c538 00e6c538
