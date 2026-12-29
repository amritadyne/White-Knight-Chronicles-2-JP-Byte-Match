#include "wkc2.h"
template<class T> struct Tb { u16 hd, k2, n, z6; u32 z8; T** d; u32 off; u32 z20[8];
 T* at(u32 i) const { return i ? *d + (i - 1) : 0; }
 u16* ix() const { return (u16*)((char*)*d + off); }
 T* idx(u32 i) const { return at(ix()[i]); }
 u32 fi(u32 k) const { u32 c = n; if (c) { const u16* x = ix(); T* b = *d; u32 lo = 0; u32 hi = c - 1; while (lo <= hi) { int m = lo + ((hi - lo) >> 1); T* e = (x[m] ? b + (x[m] - 1) : 0); if (k == e->key) { int j = m; for (; j > 0; j--) { T* p = (x[j - 1] ? b + (x[j - 1] - 1) : 0); if (k != p->key) break; } return j; } if (k < e->key) { if (m <= 0) break; hi = m - 1; } else lo = m + 1; } } return 0xffff; }
 T* find(u32 k) const { if (at(hd)) { u32 i = fi(k); if (i < n) return idx(i); } return 0; } };
struct E { u32 z[3]; u32 key; u32 y; }; struct S { char p[1528]; Tb<E> t; }; struct TT; extern TT g_011aff30; extern "C" u32 fn_000769b4(TT*, const char*, int, int, int, int);
extern "C" u32* fn_001d192c(S* s, const char* n) { E* e = s->t.find(fn_000769b4(&g_011aff30, n, 0, -1, 0, 0)); return e ? e->z : 0; }
