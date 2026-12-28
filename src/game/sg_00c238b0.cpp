// Cocktail sort, smallest key first.
#include "wkc2.h"
struct zz0_00c238b0;struct zz1_00c238b0;struct zz2_00c238b0;struct zz3_00c238b0;struct zz4_00c238b0;struct zz5_00c238b0;struct zz6_00c238b0;struct zz7_00c238b0;struct zz8_00c238b0;struct zz9_00c238b0;struct zz10_00c238b0;struct zz11_00c238b0;struct zz12_00c238b0;struct zz13_00c238b0;struct zz14_00c238b0;struct zz15_00c238b0;struct zz16_00c238b0;struct zz17_00c238b0;struct zz18_00c238b0;struct zz19_00c238b0;struct zz20_00c238b0;struct zz21_00c238b0;struct zz22_00c238b0;struct zz23_00c238b0;struct zz24_00c238b0;struct zz25_00c238b0;struct zz26_00c238b0;struct zz27_00c238b0;struct zz28_00c238b0;struct zz29_00c238b0;struct zz30_00c238b0;
struct E_00c238b0 { u32 k, a; };
static inline bool lt(const E_00c238b0& x, const E_00c238b0& y) { return x.k < y.k; }
static inline void sw(E_00c238b0& x, E_00c238b0& y) { E_00c238b0 t; __builtin_memcpy(&t, &x, sizeof(E_00c238b0)); __builtin_memcpy(&x, &y, sizeof(E_00c238b0)); __builtin_memcpy(&y, &t, sizeof(E_00c238b0)); }
extern "C" int fn_00c238b0(void* x, E_00c238b0* a, int n) { if (!a || !n) return 0; --n; for (int i = 0; ; ++i) { bool s = 0; { E_00c238b0* p = &a[i]; E_00c238b0* q = &a[i + 1]; for (int j = i + 1; j <= n; ++j) { if (!lt(*p, *q)) { sw(*p, *q); s = 1; } p = q; ++q; } } if (!s) break; --n; bool z = 0; { E_00c238b0* q = &a[n - 1]; E_00c238b0* p = &a[n]; int j = n - 1; for (; j >= i; --j) { if (!lt(*q, *p)) { sw(*q, *p); z = 1; } p = q; --q; } } if (!z) break; } return 1; }
// as .fn_00c238b0 00c238b0
