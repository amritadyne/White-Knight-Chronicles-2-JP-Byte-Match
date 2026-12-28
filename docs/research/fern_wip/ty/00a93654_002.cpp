// flags: -O2
#include "wkc2.h"
static inline u32 le(const u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Ck { int m_0, m_4; }; struct Wq { int a, b, m_8; };
char* f(Wq* p, u32 id, u32* n) { u32 h81769_ = (u32)p; u32 h81756_ = (u32)n; const u32 h81681_ = (u32)((u32*)h81756_); const u32 h81662_ = (u32)((Wq*)h81769_); Wq p_r = *p; int i = 16; __typeof__(p_r.m_8) b153 = p_r.m_8; while ((int)le(b153) > (int)i) { const u32 h81714_ = (u32)((Ck*)((char*)((Wq*)h81662_) + i)); const u32 h81623_ = (u32)((Ck*)h81714_); i = 8 + i; if (le(((Ck*)h81714_)->m_0) == id) { if (((u32*)h81681_)) *n = le(((Ck*)h81623_)->m_4); return (char*)((Wq*)h81662_) + i; } i += le(((Ck*)h81623_)->m_4); } if (((u32*)h81681_)) *((u32*)h81681_) = 0; return 0; }
// as ._Z1fP2WqjPj 00a93654
