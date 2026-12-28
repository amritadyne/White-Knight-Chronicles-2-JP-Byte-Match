// flags: -O2
#include "wkc2.h"
struct E { u32 k; u32 v; };
static inline bool lt(const E& x, const E& y) { return x.k < y.k; }
static inline void sw(E& x, E& y) { E t; __builtin_memcpy(&t, &x, sizeof(E)); __builtin_memcpy(&x, &y, sizeof(E)); __builtin_memcpy(&y, &t, sizeof(E)); }
extern "C" int fn_00c238b0(void*, E* a, int n) { u32 h__ = (u32)a; if (a == 0) return 0; if (n == 0) return 0; E* e = ((E*)h__) + n - 1; --n; for (int i = 0; ; ++i) { bool s = 0; { E* p = &a[i]; E* q = &a[i + 1]; for (int j = i + 1; j <= n; ++j) { if (!lt(*p, *q)) { sw(*p, *q); s = 1; } p = q; ++q; } } if (!s) break; --n; bool z = 0; { --e; E* p = e; E* q = e - 1; for (int j = n - 1; j >= i; --j) { if (!lt(*q, *p)) { sw(*q, *p); z = 1; } p = q; --q; } } if (!z) break; } return 1; }
