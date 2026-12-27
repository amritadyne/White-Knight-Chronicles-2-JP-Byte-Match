import bat,os
S=os.environ['S']; s=open(S+'/tym/p0_00a41d8c.cpp').read(); print(s[:700]); V=[]
for a in ('u32 i = *q; if (i > g.m_24)','int i = *q; if (i > (int)g.m_24)','int i = *q; if ((u32)i > g.m_24)','s32 i = *q; if (g.m_24 < i)','s32 i = *q; if (g.m_24 < (u32)i)','u32 i = *q; if (g.m_24 < i)'):
 for b in ('*q = 1 + i;','*q = i + 1;'):
  V.append(s.replace('s32 i = *q; if (i > g.m_24)',a).replace('*q = 1 + i;',b))
r,D=bat.score('00a41d8c',V,fl=['-O2']); print(r); print(bat.score('00a41d8c',[s],fl=['-O2','-fpermissive'])[0])
