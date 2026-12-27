#include "wkc2.h"
static inline u32 mk(u32 k) { switch (k) { case 0: return 6; case 1: return 1; case 2: return 2; case 3: return 3; case 4: return 4; case 5: return 5; case 6: return 6; case 7: return 7; default: return 6; } }
extern "C" void fn_00b2dde8(void*); extern void* VT01367238[]; extern void* VT013672b0[]; extern void* VT01367268[];
struct Ra { void** vt; u32 m_4; inline Ra() { fn_00b2dde8(this); } };
struct Ba : Ra { u32 m_8, m_12; inline Ba(u32 x, u32 y) { vt = VT01367238; m_8 = y; m_12 = x; } };
struct Bb : Ba { inline Bb(u32 x, u32 y) : Ba(x, y) { vt = VT013672b0; } };
struct Bc : Bb { u32 m_16; Bc(u32 k, u32 x, u32 y); };
Bc::Bc(u32 k, u32 x, u32 y) : Bb(x, y) { vt = VT01367268; m_16 = mk(k); }
// as ._ZN2BcC1Ejjj 00b4b034
