#include "wkc2.h"
#include "wkc2.h"
struct E { int a[7]; }; struct Q { E e[40]; int hd, tl; int cnt() const { if (hd < 0 && tl < 0) return -1; int d = tl - hd; if (d < 0) d += 40; return d; } int at(u32 i) const { return cnt() == -1 ? -1 : (int)((i + hd) % 40u); } }; struct T { char z[21200]; Q q; };
extern "C" E* fn_00577dac(T** s, u32 i) { Q* q = &(*s)->q; return &q->e[q->at(i)]; }
