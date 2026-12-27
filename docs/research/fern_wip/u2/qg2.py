exec(open(__import__('os').environ['S']+'/u2/qf7.py').read().split("H='#inc")[0])
import itertools
O=[]
for od in itertools.permutations(('m_32.i();','m_64.i();','m_72.i();')):
 for v in ('a = (vector float)(0); b = (vector float)(0);','b = (vector float)(0); a = (vector float)(0);'):
  for p in ('a = 0; b = 0;','b = 0; a = 0;'):
   for ar in ('a = 0; b = 0; c = 0;','c = 0; a = 0; b = 0;','c = 0; b = 0; a = 0;','b = 0; a = 0; c = 0;'):
    for m16 in ('B m_16 = -1;','m_16 = -1; B'):
     O.append('''#include "wkc2.h"
struct RB { virtual void k(); int m_4; RB(); };
struct Pq { u32 a, b; Pq() { a = 0; b = 0; } };
struct Pr { u32 a, b; void i() { %s } };
struct Ar { u32 a, b, c; void i() { %s } };
struct V2 { vector float a; vector float b; void i() { %s } };
struct NB : RB { Pq m_8; virtual void k(); NB() {} };
struct NO : NB { virtual void k(); NO() {} };
struct Tx : NO { int m_16; V2 m_32; Pr m_64; Ar m_72; virtual void k(); Tx(); };
Tx::Tx() { %s }
// as ._ZN2TxC1Ev 00b0d338
'''%(p,ar,v,m16.replace('B',' '.join(od))))
T('00b0d338',O)
