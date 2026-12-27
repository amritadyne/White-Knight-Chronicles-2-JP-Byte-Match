#include "wkc2.h"
#include "wkc2.h"
struct E { int a[4]; }; struct Q { E e[64]; int hd, tl; int cnt() const { if (hd < 0 && tl < 0) return -1; int d = tl - hd; if (d < 0) d += 64; return d; } int at(u32 i) const { return cnt() == -1 ? -1 : (int)((i + hd) % 64u); } }; struct T { char z[364]; Q q; };
extern "C" E* fn_00577c90(T** s, u32 i) { Q* q = &(*s)->q; if (i >= (u32)(q->cnt() + 1)) return 0; return &q->e[q->at(i)]; }
