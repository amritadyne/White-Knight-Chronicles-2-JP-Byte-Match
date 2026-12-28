// Cocktail sort, smallest key first.
#include "wkc2.h"
struct E { u32 k, a, b, c, d, e; };
static inline bool lt(const E& x, const E& y) { return x.k < y.k; }
static inline void sw(E& x, E& y) { E t; __builtin_memcpy(&t, &x, sizeof(E)); __builtin_memcpy(&x, &y, sizeof(E)); __builtin_memcpy(&y, &t, sizeof(E)); }
extern "C" void fn_00c24268(void*, E* a, int n) { --n; for (int i = 0; ; ++i) { bool s = 0; { E* p = &a[i]; E* q = &a[i + 1]; for (int j = i + 1; j <= n; ++j) { if (!lt(*p, *q)) { sw(*p, *q); s = 1; } p = q; ++q; } } if (!s) break; --n; bool z = 0; { E* p = &a[n]; E* q = &a[n - 1]; for (int j = n - 1; j >= i; --j) { if (!lt(*q, *p)) { sw(*q, *p); z = 1; } p = q; --q; } } if (!z) break; } }
