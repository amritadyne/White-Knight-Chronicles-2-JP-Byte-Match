// flags: -O2
// Cocktail sort, smallest key first.
#include "wkc2.h"
struct E { u32 k, a; };
static inline bool lt(const E& x, const E& y) { return x.k < y.k; }
static inline void sw(E& x, E& y) { E t; __builtin_memcpy(&t, &x, sizeof(E)); __builtin_memcpy(&x, &y, sizeof(E)); __builtin_memcpy(&y, &t, sizeof(E)); }
extern "C" int fn_00c238b0(void* x, E* a, int n) { if (!a || !n) return 0; --n; for (int i = 0; ; ++i) { bool s = 0; { E* p = &a[i]; E* q = &a[i + 1]; for (int j = i + 1; j <= n; ++j) { if (!lt(*p, *q)) { sw(*p, *q); s = 1; } p = q; ++q; } } if (!s) break; --n; bool z = 0; { E* q = &a[n - 1]; E* p = &a[n]; int j = n - 1; for (; j >= i; --j) { if (!lt(*q, *p)) { sw(*q, *p); z = 1; } p = q; --q; } } if (!z) break; } return 1; }

