#include "wkc2.h"
struct RB { virtual void k(); int m_4; RB(); };
struct Px { u32 a, b; Px() { b = 0; a = 0; } };
struct Pt { u32 a, b; void i() { a = 0; b = 0; } void j() { b = 0; a = 0; } };
struct NB : RB { Px m_8; virtual void k(); NB() {} };
struct NO : NB { virtual void k(); NO() {} };
struct M4 { vector float r[4]; void i() { r[0] = (vector float){1, 0, 0, 0}; r[1] = (vector float){0, 1, 0, 0}; r[2] = (vector float){0, 0, 1, 0}; r[3] = (vector float){0, 0, 0, 1}; } };
struct Tx : NO { Pt m_16; int m_24, m_28, m_32, m_36; struct Tr { vector float s, r, t; } m_48; char z[64]; M4 m_160; virtual void k(); Tx(); };
Tx::Tx() { M4* z = &m_160; Pt* t = &m_16; t->a = 0; m_48.s = (vector float){1, 1, 1, 0}; t->b = 0; m_48.r = (vector float){0, 0, 0, 1}; m_48.t = (vector float)(0); m_24 = -1; m_28 = 1; m_32 = 0; m_36 = 0; z->r[1] = (vector float){0, 1, 0, 0}; z->r[2] = (vector float){0, 0, 1, 0}; z->r[3] = (vector float){0, 0, 0, 1}; z->r[0] = (vector float){1, 0, 0, 0}; }
// as ._ZN2TxC1Ev 00b0d5a0
