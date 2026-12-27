exec(open(__import__('os').environ['S']+'/u2/qf7.py').read().split("H='#inc")[0])
O=[]
for base in (0,1):
 for f0 in ('a = 0; b = 0;','b = 0; a = 0;'):
  for fr in range(6):
   for lit in (0,):
    pre='''#include "wkc2.h"
struct RB { virtual void k(); int m_4; RB(); };
struct Px { u32 a, b; Px() { %s } };
struct Pq { u32 a, b; Pq() { a = 0; b = 0; } };
struct NB : RB { Px m_8; virtual void k(); NB() {} };
struct NO : NB { virtual void k(); NO() {} };
extern "C" { extern vector float g_0120a6b0_, g_0120a6c0_, g_0120a6d0_, g_0120a6a0_, g_0120a6e0_; }
'''%f0
    M4='struct M4 { vector float r[4]; M4() { r[0] = g_0120a6c0_; r[1] = g_0120a6d0_; r[2] = g_0120a6e0_; r[3] = g_0120a6b0_; } };\n'
    if fr&1: M4=M4.replace('M4() { ','M4() { i(); } void i() { ')
    ct=['m_16.a = 0; m_16.b = 0; m_24 = -1; m_28 = 1; m_32 = 0; m_36 = 0; m_48 = g_0120a6a0_; m_64 = g_0120a6b0_; m_80 = (vector float)(0);','m_24 = -1; m_28 = 1; m_32 = 0; m_36 = 0; m_80 = (vector float)(0); m_48 = g_0120a6a0_; m_64 = g_0120a6b0_;','m_80 = (vector float)(0); m_48 = g_0120a6a0_; m_64 = g_0120a6b0_; m_24 = -1; m_36 = 0; m_28 = 1; m_32 = 0;'][fr//2]
    O.append(pre+M4+'struct Tx : NO { Pq m_16; int m_24, m_28, m_32, m_36; vector float m_48, m_64, m_80; char z[64]; M4 m_160; virtual void k(); Tx(); };\nTx::Tx() { %s }\n// as ._ZN2TxC1Ev 00b0d5a0\n'%ct)
T('00b0d5a0',list(dict.fromkeys(O)),1600)
