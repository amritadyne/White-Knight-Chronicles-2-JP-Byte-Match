#include "wkc2.h"
struct Ft { int z[15]; void (*m_60)(u32, u32); int y[9]; int (*m_100)(u32, u32); }; extern "C" { extern Ft* g_01531668_; }
void f(u32 a, u32 b, int c) { if (g_01531668_) { if (!c) g_01531668_->m_100(a, b); else g_01531668_->m_60(a, b); } }
// as ._Z1fjji 00a2fed8
