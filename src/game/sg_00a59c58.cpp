#include "wkc2.h"
struct Pp_00a59c58 { int a, b; };
struct Vt_00a59c58 { int z[4]; u32 (*m_16)(void*, Pp_00a59c58); }; struct Ob_00a59c58 {  Pp_00a59c58 p; }; extern "C" { extern Vt_00a59c58 g_01354784_; extern void* g_015349d0_[]; }
static inline u32 cl(Pp_00a59c58 p) { return g_01354784_.m_16(g_015349d0_[0], p); } static inline u32 cr(const Pp_00a59c58& p) { return g_01354784_.m_16(g_015349d0_[0], p); }
u32 f_00a59c58(Ob_00a59c58* o) { if (!o) return 0; Pp_00a59c58 t = o->p; return g_01354784_.m_16(g_015349d0_[0], t); }
// as ._Z10f_00a59c58P11Ob_00a59c58 00a59c58
