#include "wkc2.h"
typedef u32 __attribute__((may_alias)) ua; // read and written through a union in the original
struct S80 { void *m_0, *m_4; void* m_8; char* p; u64 m_16; u32 m_24; void cl() { m_16 = 0; m_0 = m_4 = 0; } S80() : m_8(0), m_24(0) { } }; struct S2 { void *m_0, *m_4; S2() : m_0(0), m_4(0) { } }; struct Pq { char z[48]; void* m_48; S2 m_52; int y[3]; S2 m_72; S80 m_80; char x[40]; u32 m_152; char w[60]; u32 m_216; ua m_220, m_224; Pq(void* a); };
Pq::Pq(void* a) : m_48(0), m_216(0), m_220(0x46494f53), m_224(0x6f626a20) { m_52.m_0 = a; m_80.cl(); m_152 = 0; }
// as ._ZN2PqC1EPv 00aca484
