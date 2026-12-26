extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct E { u32 a[76]; }; struct PL { u64 b[4]; E e[256]; }; PL pl __asm__("lbl_PL");
static inline bool tst(u64* b, int i) { return (b[i / 64] >> (63 - i % 64)) & 1; }
E* f(u32 k) { for (int i = 0; i < 256; i++) { if ((pl.b[i / 64] >> (63 - i % 64)) & 1 && pl.e[i].a[0] == k) return &pl.e[i]; } return 0; }
// as ._Z1fj 00ada438
