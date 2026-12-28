// Binary search in a table sorted by its first member.
#include "wkc2.h"
struct rec { u32 key; char b[12]; };
static inline rec* at(rec* r, int i) { return &r[i]; }
static inline int mid(int a, int b) { return a + ((b - a + 1) >> 1); }
static inline int midr(int a, int b) { int n = b - a + 1; return a + (n >> 1); }
static inline void midp(int a, int b, int& m) { m = a + ((b - a + 1) >> 1); }
static inline int cmp(u32 a, u32 b) { return a == b ? 0 : a < b ? -1 : 1; }
extern "C" rec* fn_00c23da8(void* t, rec* r, u32 key, int n)
{
    if (r == 0) return 0;
    int lo = 0; int hi = n - 1;
    while (!(hi < lo)) {
        int h = (hi - lo + 1) >> 1; int m = lo + h;
        rec* x = &r[m];
        if (x->key == key) return x;
        if ((u32)key < x->key) hi = m - 1;
        else lo = m + 1;
    }
    return 0;
}
