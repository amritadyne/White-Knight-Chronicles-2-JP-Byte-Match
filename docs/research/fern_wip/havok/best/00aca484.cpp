#include "wkc2.h"
struct S80 { void *m_0, *m_4, *m_8; int p; u64 m_16; int m_24; S80() : m_8(0), m_16(0), m_24(0) { } }; struct S2 { void *m_0, *m_4; S2() : m_0(0), m_4(0) { } }; struct Pq { char z[48]; void* m_48; S2 m_52; int y[3]; S2 m_72; S80 m_80; char x[40]; int m_152; char w[60]; int m_216; u32 m_220, m_224; Pq(void* a); };
Pq::Pq(void* a) : m_48(0), m_216(0), m_220(0x46494f53), m_224(0x6f626a20) { m_152 = 0; m_52.m_0 = a; }
// as ._ZN2PqC1EPv 00aca484
