#include "wkc2.h"
struct Q; extern "C" bool fn_0037a360(Q*); struct K { int z; u32 key; }; struct Rec { u32 key; char q[16]; }; struct Tab { char p0[2880]; Q* data; char p1[32]; Rec* list; u16 z; u16 count; };
struct L { inline static Rec& rf(Rec* l, int i) { return l[i]; } };
extern "C" Rec* fn_0042d000(Tab* a, u32 key) { if (!a->data) return 0; if (!a->list) return 0; if (!a->count) return 0; if (!fn_0037a360(a->data)) return 0; int hi; int m; int lo; lo = 0; hi = a->count - 1; while (hi >= lo) { int d = ((hi - lo + 1) >> 1); m = d + lo; Rec* p = &L::rf(a->list, m); if (p->key == key) return p; if (key < p->key) hi = --m; else lo = ++m; } return 0; }
