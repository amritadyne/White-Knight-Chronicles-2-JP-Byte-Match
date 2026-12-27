#include "wkc2.h"
struct Pp_00a59f38 { int a, b; };
struct Vt_00a59f38 { int z[4]; u32 (*m_16)(void*, Pp_00a59f38); }; struct Ob_00a59f38 { char z[300]; Pp_00a59f38 p; }; extern "C" { extern Vt_00a59f38 g_01354784_; extern void* g_015349d0_[]; }
static inline u32 cl(Pp_00a59f38 p) { return g_01354784_.m_16(g_015349d0_[1], p); } static inline u32 cr(const Pp_00a59f38& p) { return g_01354784_.m_16(g_015349d0_[1], p); }
u32 f_00a59f38(Ob_00a59f38* o) { if (!o) return 0; Pp_00a59f38 t = o->p; return g_01354784_.m_16(g_015349d0_[1], t); }
// as ._Z10f_00a59f38P11Ob_00a59f38 00a59f38
