#include "wkc2.h"
struct RB { virtual void k(); int m_4; RB(); };
struct Pq { u32 a, b; Pq() { a = 0; b = 0; } };
struct Pr { u32 a, b; void i() { a = 0; b = 0; } };
struct Ar { u32 a, b, c; void i() { c = 0; b = 0; a = 0; } };
struct V2 { vector float a; vector float b; void i() { a = (vector float)(0); b = (vector float)(0); } };
struct NB : RB { Pq m_8; virtual void k(); NB() {} };
struct NO : NB { virtual void k(); NO() {} };
struct Tx : NO { int m_16; V2 m_32; Pr m_64; Ar m_72; virtual void k(); Tx(); };
Tx::Tx() { m_16 = -1; m_32.i(); m_64.i(); m_72.i(); }
// as ._ZN2TxC1Ev 00b0d338
