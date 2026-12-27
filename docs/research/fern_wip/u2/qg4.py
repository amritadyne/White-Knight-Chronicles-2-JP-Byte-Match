exec(open(__import__('os').environ['S']+'/u2/qf7.py').read().split("H='#inc")[0])
import itertools
O=[]
f0='b = 0; a = 0;'
VS={'m_80':'m_80 = (vector float)(0);','m_48':'m_48 = (vector float){1, 1, 1, 0};','m_64':'m_64 = (vector float){0, 0, 0, 1};'}
IS=['m_24 = -1; m_28 = 1; m_32 = 0; m_36 = 0;','m_24 = -1; m_36 = 0; m_28 = 1; m_32 = 0;']
for vo in itertools.permutations(VS):
  for i in IS:
   for k in (0,1):
    for pq in ('Pq','Px'):
     for kk in (0,1):
      vv=' '.join(VS[x] for x in vo)
      ct=(i+' '+vv) if k else (vv+' '+i)
      pre='''#include "wkc2.h"
struct RB { virtual void k(); int m_4; RB(); };
struct Px { u32 a, b; Px() { b = 0; a = 0; } };
struct Pq { u32 a, b; Pq() { a = 0; b = 0; } };
struct NB : RB { Px m_8; virtual void k(); NB() {} };
struct NO : NB { virtual void k(); NO() {} };
struct M4 { vector float r[4]; M4() { %s } void i() { r[0] = (vector float){1, 0, 0, 0}; r[1] = (vector float){0, 1, 0, 0}; r[2] = (vector float){0, 0, 1, 0}; r[3] = (vector float){0, 0, 0, 1}; } };
struct Tx : NO { %s m_16; int m_24, m_28, m_32, m_36; vector float m_48, m_64, m_80; char z[64]; M4 m_160; virtual void k(); Tx(); };
Tx::Tx() { %s }
// as ._ZN2TxC1Ev 00b0d5a0
'''%('i();' if kk else '',pq,ct+('' if kk else ' m_160.i();'))
      O.append(pre)
T('00b0d5a0',list(dict.fromkeys(O)),1300)
