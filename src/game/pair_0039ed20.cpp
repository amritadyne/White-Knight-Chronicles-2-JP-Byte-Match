#include "wkc2.h"
struct S { char p[6]; u8 t[1]; };
extern "C" {
extern "C" void fn_0039ed20(S* s, const u8* d, u32 k_) { u8 k = k_; if (k == 3) { for (int j = 0; j != 3; j++) for (int i = 0; i != 8; i++) { u8 v = 0; if (d) v = (*(__typeof__(&d[0]))(i * sizeof(d[0]) + (u32)&d[0])); s->t[784 + j * 8 + i] = v; } } else for (int i = 0; i != 8; i++) { u8 v = 0; if (d) v = (*(__typeof__(&d[0]))(i * sizeof(d[0]) + (u32)&d[0])); s->t[784 + k * 8 + i] = v; } }
}
