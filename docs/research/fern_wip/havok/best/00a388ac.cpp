#include "wkc2.h"
struct Qx { char z[1100]; void* m_1100; }; struct Ft { int z[42]; void (*m_168)(void*, const char*, const char*, u32); }; extern "C" { extern Ft* g_01531664_; }
extern "C" void fn_00a401d8(const void*, u16*);
int f(Qx* q, int, const char* a, const char* b) { u16 n = 0; fn_00a401d8(b, &n); u32 r = n + 2; if (q && q->m_1100 && g_01531664_) g_01531664_->m_168(q->m_1100, a + 1, b + 2, n); return (u16)r; }
// as ._Z1fP2QxiPKcS2_ 00a388ac
