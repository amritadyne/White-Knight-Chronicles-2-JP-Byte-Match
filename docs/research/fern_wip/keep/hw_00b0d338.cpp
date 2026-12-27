#include "wkc2.h"
struct RB { virtual void k(); int m_4; RB(); };
struct Pq { u32 a, b; Pq() { a = 0; b = 0; } };
struct Ar { u32 a, b, c; void i(u32 k) { if (k == 0) a = 0; else if (k == 1) b = 0; else c = 0; } };
struct V2 { vector float a; vector float b; void i(u32 k) { if (k) b = (vector float)(0); else a = (vector float)(0); } };
struct Ar2 { u32 a, b; void i(u32 k) { if (k == 0) a = 0; else b = 0; } };
struct NB : RB { Pq m_8; virtual void k(); NB() {} };
struct NO : NB { virtual void k(); NO() {} };
struct Tx : NO { int m_16; V2 m_32; Ar2 m_64; Ar m_72; virtual void k(); Tx(); };
Tx::Tx() { m_16 = -1; m_32.i(0); m_32.i(1); m_64.i(0); m_64.i(1); m_72.i(1); m_72.i(2); m_72.i(0); }
// as ._ZN2TxC1Ev 00b0d338
