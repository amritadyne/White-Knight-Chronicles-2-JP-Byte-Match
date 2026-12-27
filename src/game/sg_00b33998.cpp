#include "wkc2.h"
struct Es_00b33998 { const char* m_0; int m_4; u8 m_8; };
struct Bq_00b33998 { u32 m_0; u32 m_4; Es_00b33998* m_8; u32 m_12; u8 m_16; u32 m_20; };
struct Mu_00b33998 { char z[24]; }; struct Cv_00b33998 { char z[8]; };
struct Fq_00b33998 : Bq_00b33998 { u32 m_24, m_28; Mu_00b33998 m_32, m_56; Cv_00b33998 m_80, m_88; int m_96; u32 m_100; };
extern "C" { int fn_0105af08(Mu_00b33998*, u64); int fn_0105af28(Mu_00b33998*); int fn_0105af48(Cv_00b33998*); void fn_00b2e380(u32, u32); int fn_0105b1c8(Mu_00b33998*); u32 fn_00b2e4dc(u32, u32); void fn_00bcc1d0(const char*, ...); }
void* f_00b33998(Fq_00b33998* q, int* z, u32* ix) { *z = 0; fn_0105af08(&q->m_32, 0); void* r = 0; if ((1 + q->m_28) % q->m_0 != q->m_24) { *ix = q->m_28; u32 w = *ix; r = (void*)((Es_00b33998*)((w << 4) - (w << 2) + (u32)q->m_8))->m_0; u32 v = q->m_28; *z = q->m_12; ((&q->m_8[v]))->m_8 = 0; } fn_0105af28(&q->m_32); return r; }
// as ._Z10f_00b33998P11Fq_00b33998PiPj 00b33998
