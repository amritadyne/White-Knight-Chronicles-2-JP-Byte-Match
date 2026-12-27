exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
h='struct Bs { u32 m_0; int m_4; u32 m_8, m_12; int m_16, m_20, m_24; };\n#define ER(x) { s->m_24 = x; return 0; }\n'
K=((-21555&0xffff)<<16)|48314
O=[]
H1='if (s->m_0 != %uu) ER(5) if (s->m_24) ER(s->m_24) '%K
W='if (*v > 0x7ffe) ER(2) if (*v > 127) { *(u8*)s->m_12 = (*v >> 8) | 128; s->m_12++; } *(u8*)s->m_12 = *v;'
R='*v = *(u8*)s->m_12; if (*v & 128) { s->m_12++; *v = (*v << 8) & 0x7f00; *v |= *(u8*)s->m_12; } if (*v > 0x7ffe) ER(X)'
C2=['if (s->m_8 <= s->m_12) ER(2) if (!s->m_12) ER(2) ','if (s->m_8 <= s->m_12 || !s->m_12) ER(2) ']
C8=['if (s->m_8 - s->m_12 <= 1) ER(8) ','if (s->m_8 - s->m_12 < 2) ER(8) ']
for c2 in C2:
 for x in ('2','s->m_16'):
  r=R.replace('X',x)
  for body in ('if (s->m_16 == 1) { %s } else if (s->m_16 == 2) { %s } s->m_12++; return 1;'%(W,r),'switch (s->m_16) { case 1: { %s break; } case 2: { %s break; } } s->m_12++; return 1;'%(W,r),'if (s->m_16 != 1) { if (s->m_16 == 2) { %s } } else { %s } s->m_12++; return 1;'%(r,W)):
   O.append((h,H1+c2+C8[0]+body)); O.append((h,H1+c2+'if (s->m_8 - s->m_12 > 1) { %s } ER(8)'%body))
   O.append((h,H1+'if (s->m_8 > s->m_12 && s->m_12) { if (s->m_8 - s->m_12 > 1) { %s } ER(8) } ER(2)'%body))
A('00a410f8','Bs* s, u16* v','P2BsPt',O,'u32',1200)
