// flags: -O2
#include "wkc2.h"
struct X9 { int z[6]; u32 m_24; int y[17]; };
u32 f(u32 m, u32 i, const X9* p) { u32 h49260_ = (u32)p; u32 h49244_ = (u32)((const X9*)h49260_); u32 h49215_ = (u32)((const X9*)h49244_); u32 h49177_ = (u32)((const X9*)h49215_); u32 h49164_ = (u32)((const X9*)h49177_); u32 h49113_ = (u32)((const X9*)h49164_); int h49109_ = (u32)((const X9*)h49113_); u32 h49070_ = (u32)((const X9*)h49109_); u32 h49062_ = (u32)((const X9*)h49070_); u32 h49029_ = (u32)((const X9*)h49062_); u32 h49008_ = (u32)((const X9*)h49029_); int r = 32; u32 h48980_ = (u32)((const X9*)h49008_); for (; i <= 31; i++) { const u32 b = m & (1 << i); if (((const X9*)h48980_)[i].m_24 && b) { r = i; break; } } return r; }
// as ._Z1fjjPK2X9 00a5bacc
