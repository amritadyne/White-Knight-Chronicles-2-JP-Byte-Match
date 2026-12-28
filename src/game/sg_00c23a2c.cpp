// Cocktail sort, smallest key first.
#include "wkc2.h"
struct E_00c23a2c { u32 k, a[28]; };
static inline bool lt(const E_00c23a2c& x, const E_00c23a2c& y) { return x.k < y.k; }
static inline void sw(E_00c23a2c& x, E_00c23a2c& y) { E_00c23a2c t; __builtin_memcpy(&t, &x, sizeof(E_00c23a2c)); __builtin_memcpy(&x, &y, sizeof(E_00c23a2c)); __builtin_memcpy(&y, &t, sizeof(E_00c23a2c)); }
extern "C" int fn_00c23a2c(void* x, E_00c23a2c* a, int n) { if (!a || !n) return 0; --n; for (int i = 0; ; ++i) { bool s = 0; { E_00c23a2c* p = &a[i]; E_00c23a2c* q = &a[i + 1]; for (int j = i + 1; j <= n; ++j) { if (!lt(*p, *q)) { sw(*p, *q); s = 1; } p = q; ++q; } } if (!s) break; --n; bool z = 0; { E_00c23a2c* p = &a[n]; E_00c23a2c* q = &a[n - 1]; for (int j = n - 1; j >= i; --j) { if (!lt(*q, *p)) { sw(*q, *p); z = 1; } p = q; --q; } } if (!z) break; } return 1; }
// as .fn_00c23a2c 00c23a2c
