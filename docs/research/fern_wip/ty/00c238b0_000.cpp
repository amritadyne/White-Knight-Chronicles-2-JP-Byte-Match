// flags: -O2
// Cocktail sort, smallest key first.
#include "wkc2.h"
struct zz0;struct zz1;struct zz2;struct zz3;struct zz4;struct zz5;struct zz6;struct zz7;struct zz8;struct zz9;struct zz10;struct zz11;struct zz12;struct zz13;struct zz14;struct zz15;struct zz16;struct zz17;struct zz18;struct zz19;struct zz20;struct zz21;struct zz22;struct zz23;struct zz24;struct zz25;struct zz26;struct zz27;struct zz28;struct zz29;struct zz30;
struct E { u32 k, a; };
static inline bool lt(const E& x, const E& y) { return x.k < y.k; }
static inline void sw(E& x, E& y) { E t; __builtin_memcpy(&t, &x, sizeof(E)); __builtin_memcpy(&x, &y, sizeof(E)); __builtin_memcpy(&y, &t, sizeof(E)); }
extern "C" int fn_00c238b0(void* x, E* a, int n) { if (!a || !n) return 0; --n; for (int i = 0; ; ++i) { bool s = 0; { E* p = &a[i]; E* q = &a[i + 1]; for (int j = i + 1; j <= n; ++j) { if (!lt(*p, *q)) { sw(*p, *q); s = 1; } p = q; ++q; } } if (!s) break; --n; bool z = 0; { E* q = &a[n - 1]; E* p = &a[n]; int j = n - 1; for (; j >= i; --j) { if (!lt(*q, *p)) { sw(*q, *p); z = 1; } p = q; --q; } } if (!z) break; } return 1; }

