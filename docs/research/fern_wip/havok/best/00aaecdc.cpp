#include "wkc2.h"
struct En { char* m_0; int z; int m_8; int m_12; }; struct Qu { En* m_0; int m_4; u32 m_8; u32 m_12; int z[2]; int m_24; int y; int m_32; int m_36; };
static inline int sys(u64 n, u64 a, u64 b) { register u64 r11 __asm__("11") = n; register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
char* f(Qu* q) { if (!q) return 0; sys(102, q->m_8, 0); if (q->m_36) return 0; for (;;) { for (q->m_32 = 0; q->m_32 < q->m_4; q->m_32++) { En* e = &q->m_0[q->m_32]; if (e->m_12 > 0) return e->m_0 + ({ __typeof__((q->m_24)+0) b_ = q->m_24; __typeof__((e->m_8)+0) a_ = e->m_8; a_ * b_; }); } sys(107, q->m_12, 0); if (q->m_36) return 0; } }
// as ._Z1fP2Qu 00aaecdc
