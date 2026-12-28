// flags: -O2
#include "wkc2.h"
struct En { char* m_0; int z; int m_8; int m_12; }; struct Qu { En* m_0; int m_4; int m_8; int m_12; int z[2]; int m_24; int y; int m_32; int m_36; };
static inline int sys(u64 n, u64 a, u64 b) { register u64 r11 __asm__("11") = n; register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
char* f(Qu* q) { u32 h__ = (u32)q; if (!q) return 0; sys(102, q->m_8, 0); if (q->m_36) return 0; for (;;) { for (((Qu*)h__)->m_32 = 0; ((Qu*)h__)->m_32 < ((Qu*)h__)->m_4; ((Qu*)h__)->m_32++) { En* e = &((Qu*)h__)->m_0[((Qu*)h__)->m_32]; if (e->m_12 > 0) return e->m_0 + e->m_8 * ((Qu*)h__)->m_24; } sys(107, ((Qu*)h__)->m_12, 0); if (((Qu*)h__)->m_36) return 0; } }
// as ._Z1fP2Qu 00aaecdc
