import os; from clm import *
pre='''#include "wkc2.h"
struct RB { virtual void k(); int m_4; RB(); };
struct Px { u32 a, b; Px() { b = 0; a = 0; } };
struct Pt { u32 a, b; void i() { a = 0; b = 0; } void j() { b = 0; a = 0; } };
struct NB : RB { Px m_8; virtual void k(); NB() {} };
struct NO : NB { virtual void k(); NO() {} };
struct M4 { vector float r[4]; void i() { r[0] = (vector float){1, 0, 0, 0}; r[1] = (vector float){0, 1, 0, 0}; r[2] = (vector float){0, 0, 1, 0}; r[3] = (vector float){0, 0, 0, 1}; } };
struct Tx : NO { Pt m_16; int m_24, m_28, m_32, m_36; vector float m_48, m_64, m_80; char z[64]; M4 m_160; virtual void k(); Tx(); };
Tx::Tx() { @@ }
// as ._ZN2TxC1Ev 00b0d5a0
'''
st=['m_80 = (vector float)(0);','m_64 = (vector float){0, 0, 0, 1};','m_48 = (vector float){1, 1, 1, 0};','m_24 = -1;','m_28 = 1;','m_32 = 0;','m_36 = 0;']
for m in (['m_160.i();','m_16.j();'],['m_160.i();','m_16.i();']):
  b,s=climb('00b0d5a0',pre,m[1:]+st+m[:1],8)
  open(S+('/keep/hx_00b0d5a0.cpp' if b else '/gm/x3_00b0d5a0.cpp'),'w').write(s)
