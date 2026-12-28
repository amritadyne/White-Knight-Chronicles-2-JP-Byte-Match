// flags: -O2
#include "wkc2.h"
struct Hh { u32 z[2]; void* m_8; int (*m_12)(void*, void*); u32 m_16; int (*m_20)(void*, void*); u32 m_24; }; struct Ar { Hh* h; void* b; }; struct Xx { void* m_0; };
struct T3 { u32 z[2]; u32 (*m_8)(Ar*); u32 y[3]; void (*m_24)(Ar*); }; extern const T3 g_013547f4_;
bool f(Xx* q, Ar a) { char* d = (char*)__builtin_alloca(g_013547f4_.m_8(&a)); u32 h__ = (u32)d; if (q == 0) return 0; char* c = ((char*)h__); int n = a.h->m_24; a.b = ((char*)h__); void* m = q->m_0; u32 k = n > 1 ? a.h->m_16 / n : a.h->m_16; for (int i = 0; i < n; i++) { if (a.h->m_20(m, c) == 0) return 0; if (a.h->m_12(a.h->m_8, a.b) == 0) { g_013547f4_.m_24(&a); return 0; } c += k; } return 1; }
// as ._Z1fP2Xx2Ar 00a654c8
