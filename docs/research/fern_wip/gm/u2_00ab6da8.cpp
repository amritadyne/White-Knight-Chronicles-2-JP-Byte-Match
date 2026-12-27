#include "wkc2.h"
struct Al { virtual void* v0(void*, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); }; extern Ap g_0141c5d8_;
static inline const u32& mx(const u32& a, const u32& b) { return a < b ? b : a; }
static inline const u32& mx2(const u32& a, const u32& b) { return b > a ? b : a; }
void* f(void* p, u32 f, u32 n) { return g_0141c5d8_.m_8->v0(p, f | 256 | mx2(n, 2), 0, 0); }
// as ._Z1fPvjj 00ab6da8
