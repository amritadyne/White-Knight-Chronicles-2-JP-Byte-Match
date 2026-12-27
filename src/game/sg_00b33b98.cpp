#include "wkc2.h"
struct Mu_00b33b98; struct Cv_00b33b98; extern "C" { int fn_0105af08(Mu_00b33b98*, u64); int fn_0105af28(Mu_00b33b98*); int fn_0105af48(Cv_00b33b98*); int fn_0105b1c8(Mu_00b33b98*); void fn_00b2e380(u32, u32); u32 fn_00b2e4dc(u32, u32); void fn_00bcc1d0(const char*, ...); }
struct Es_00b33b98 { u32 m_0; int m_4; u8 m_8; };
struct Bq_00b33b98 { u32 m_0; u32 m_4; Es_00b33b98* m_8; u32 m_12; u8 m_16; u32 m_20; ~Bq_00b33b98() { if (m_16) fn_00b2e380(m_4, m_20); } };
struct Mu_00b33b98 { char z[24]; }; struct Cv_00b33b98 { char z[8]; };
struct Fq_00b33b98 : Bq_00b33b98 { u32 m_24, m_28; Mu_00b33b98 m_32, m_56; Cv_00b33b98 m_80, m_88; int m_96; u32 m_100; ~Fq_00b33b98(); };
static inline int sy1(u32 k, u64 a) { register u64 r3 __asm__("3") = a; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r4", "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)r3; }
Fq_00b33b98::~Fq_00b33b98() { sy1(91, m_100); fn_0105af48(&m_80); fn_0105af48(&m_88); fn_0105b1c8(&m_32); int r = fn_0105b1c8(&m_56); if (r) fn_00bcc1d0("sys_lwmutex_destroy failed: %d\n", r); }
// as ._ZN11Fq_00b33b98D2Ev 00b33b98
// as ._ZN11Fq_00b33b98D1Ev 00b33c7c
