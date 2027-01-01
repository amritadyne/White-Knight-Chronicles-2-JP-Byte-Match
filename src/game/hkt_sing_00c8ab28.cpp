#include "wkc2.h"
typedef __vector float V4;
union U { float f[4]; V4 q; };
struct Q { V4 q; Q(float x, float y, float z, float w) { U u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.f[3] = w; q = u.q; } }; extern Q g_01557230; Q g_01557230(0, 0, 0, 1);
// as ._Z41__static_initialization_and_destruction_0ii 00c8ab28
