// Cocktail sort, smallest key first.
#include "wkc2.h"
struct E_00c23fe4 { u32 k, a[7]; };
static inline bool lt(const E_00c23fe4& x, const E_00c23fe4& y) { return x.k < y.k; }
static inline void sw(E_00c23fe4& x, E_00c23fe4& y) { E_00c23fe4 t; __builtin_memcpy(&t, &x, sizeof(E_00c23fe4)); __builtin_memcpy(&x, &y, sizeof(E_00c23fe4)); __builtin_memcpy(&y, &t, sizeof(E_00c23fe4)); }
extern "C" void fn_00c23fe4(void*, E_00c23fe4* a, int n) { --n; for (int i = 0; ; ++i) { bool s = 0; { E_00c23fe4* p = &a[i]; E_00c23fe4* q = &a[i + 1]; for (int j = i + 1; j <= n; ++j) { if (!lt(*p, *q)) { sw(*p, *q); s = 1; } p = q; ++q; } } if (!s) break; --n; bool z = 0; { E_00c23fe4* p = &a[n]; E_00c23fe4* q = &a[n - 1]; for (int j = n - 1; j >= i; --j) { if (!lt(*q, *p)) { sw(*q, *p); z = 1; } p = q; --q; } } if (!z) break; } }
// as .fn_00c23fe4 00c23fe4
