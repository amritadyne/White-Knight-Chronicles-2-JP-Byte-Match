exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
h='struct Bk { u32 z[7]; u32 m_28, m_32, m_36, m_40, m_44; }; struct Po { u32 m_0, m_4, m_8, m_12, m_16, m_20; Bk* m_24; Bk* m_28; INL }; extern "C" Bk* fn_00bcdc60(u32);\nstatic inline void* operator new(__SIZE_TYPE__, void* p) { return p; }\n'
h='struct Bk { u32 m_0, m_4, m_8, m_12, m_16, m_20, m_24, m_28, m_32, m_36, m_40, m_44; }; struct Po { u32 m_0, m_4, m_8, m_12, m_16, m_20; Bk* m_24; Bk* m_28; }; extern "C" Bk* fn_00bcdc60(u32);\n'
Z='b->m_0 = 0; b->m_4 = 0; b->m_8 = 0; b->m_12 = 0; b->m_16 = 0; b->m_20 = 0; b->m_24 = 0;'
Z2='b->m_36 = 0; b->m_40 = 0; b->m_44 = 0;'
for z in (Z+' '+Z2, Z.replace('b->m_0 = 0; ','')+' '+Z2+' b->m_0 = 0;'):
 for t in itertools.permutations(('p->m_0 = d;','p->m_4 = c;','p->m_8 = a;','p->m_12 = n;')):
  for bb in ('b->m_28 = a; b->m_32 = a + n; p->m_24 = b; p->m_28 = b;','b->m_28 = a; b->m_32 = a + n; p->m_28 = b; p->m_24 = b;'):
   O.append((h,'Bk* b = fn_00bcdc60(48); '+z+' '+bb+' '+' '.join(t))); O.append((h,' '.join(t)+' Bk* b = fn_00bcdc60(48); '+z+' '+bb))
A('00b321c8','Po* p, u32 a, u32 n, u32 c, u32 d','P2Pojjjj',O,'void',700)
