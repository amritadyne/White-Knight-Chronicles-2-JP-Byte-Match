#include "wkc2.h"
struct E { u32 t[19]; }; struct S { E e[32]; u32 y; u16 n; u16 id; }; extern "C" void fn_00bc2ee0(void*, const void*, u32); extern "C" static void __attribute__((noinline)) stub_001aa744(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" u32 fn_001aa7fc(S* s, const E* p, int n) { if (!p || !n) return -1; if ((u32)(n + s->n) > 32) stub_001aa744(s); u16 k = s->id; if (k > 7) return -1; u32 r = k; fn_00bc2ee0(&s->e[s->n], p, n * sizeof(E) / 4 * 4); s->n += n; if (s->n > 31) stub_001aa744(s); return r; }
}
