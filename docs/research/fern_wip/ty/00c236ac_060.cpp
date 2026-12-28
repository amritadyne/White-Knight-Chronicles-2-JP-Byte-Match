// flags: -O2
#include "wkc2.h"
struct E { u8 k; u16 a, b; };
static inline bool lt(const E& x, const E& y) { return x.k < y.k; }
static inline void sw(E& x, E& y) { E t; __builtin_memcpy(&t, &x, sizeof(E)); __builtin_memcpy(&x, &y, sizeof(E)); __builtin_memcpy(&y, &t, sizeof(E)); }
extern "C" void fn_00c236ac(void*, E* a, int n) { E* e = a + n - 2; bool i = 0; --n; bool s; do { s = 0; { E* q = 1 + a; E* p = a; for (u32 j = i + 1; j <= n; ++j) { if (!lt(*p, *q)) { sw(*p, *q); s = 1; } p = q; q++; } } if (!s) break; s = 0; n--; { E* p = e; E* q = e - 1; for (int j = n - 1; j >= i; --j) { if (!lt(*q, *p)) { sw(*q, *p); s = 1; } p = q; --q; } } i++; ++a; --e; } while (s); }
