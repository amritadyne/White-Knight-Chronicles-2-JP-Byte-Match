exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
h='struct Vb { int m_0; u32 m_4; u32 m_8; u16 m_12, m_14, m_16, m_18, m_20; int m_24[4]; }; extern "C" void* fn_00bc80a0(void*, int, u32);\n'
O=[]
C3=['p->m_16 = 0; p->m_18 = 12; p->m_12 = 20; p->m_14 = 2;','p->m_14 = 2; p->m_12 = 20; p->m_16 = 0; p->m_18 = 12;','p->m_12 = 20; p->m_14 = 2; p->m_16 = 0; p->m_18 = 12;']
C7=['p->m_16 = 0; p->m_18 = 12; p->m_20 = 20; p->m_12 = 36; p->m_14 = 3;','p->m_14 = 3; p->m_12 = 36; p->m_16 = 0; p->m_18 = 12; p->m_20 = 20;','p->m_12 = 36; p->m_14 = 3; p->m_16 = 0; p->m_18 = 12; p->m_20 = 20;']
C1=['p->m_12 = 12; p->m_14 = 1;','p->m_14 = 1; p->m_12 = 12;','p->m_14 = 1; p->m_12 = 12;']
C3b=['p->m_12 = p->m_12 + 12; ']
E=' p->m_%d = p->m_12; p->m_12 += %d;'
al1=['p->m_12 += 12; p->m_14 = 1;','p->m_14++; p->m_12 += 12;']
for a,b,c in list(zip(C1,C3,C7)):
 for sw in ('switch (k) { case 1: %s break; case 3: %s break; case 7: %s break; }'%(a,b,c),'if (k == 3) { %s } else if (k == 7) { %s } else if (k == 1) { %s }'%(b,c,a)):
  for tr in ('if (n > 8) __asm__ volatile ("tw 31,1,1");',):
   O.append((h,tr+' p->m_0 = k; p->m_4 = f; p->m_8 = n; p->m_12 = 0; p->m_16 = 0; p->m_18 = 0; p->m_20 = 0; %s fn_00bc80a0(p->m_24, 0, p->m_12 * p->m_8);'%sw))
# bit flags: 1 pos, 2 normal, 4 uv: each adds 12/8/16
A('00aff8e4','Vb* p, int k, u32 n, u32 f','P2Vbijj',O,'void',1500)
