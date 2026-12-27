exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
s=open(S+'/rtok/00ac076c.cpp').read(); V=[]
i=s.index('for (int i'); j=s.index('fn_00adfd88(p->m_328);')
s=s.replace('Da* zz0_ = p;','') ; i=s.index('for (int i'); j=s.index('fn_00adfd88(p->m_328);')
for lp in ('for (int i = 0; i < 3; i++)','for (u32 i = 0; i < 3; i++)','for (int i = 0; i != 3; i++)'):
 for c in ('Sl* s = &p->m_396[i];','Sl* s = p->m_396 + i;','Sl& s_ = p->m_396[i]; Sl* s = &s_;','Sl* s = (Sl*)(i * 32 + (u32)p + 396);','Sl* s = (Sl*)((char*)p + i * 32 + 396);','u32 o = i * 32; Sl* s = (Sl*)(o + (char*)p + 396);','char* c = i * 32 + (char*)p; Sl* s = (Sl*)(c + 396);'):
  for b in ('if (s->m_0) A->v4(s->m_0, p->m_392 | 0x10640100, 0, 0); s->m_0 = 0; s->m_20 = 0;','if (s->m_0) A->v4(p->m_396[i].m_0, p->m_392 | 0x10640100, 0, 0); p->m_396[i].m_0 = 0; p->m_396[i].m_20 = 0;','if (p->m_396[i].m_0) A->v4(s->m_0, p->m_392 | 0x10640100, 0, 0); s->m_0 = 0; s->m_20 = 0;'):
   V.append(s[:i]+lp+' { '+c+' '+b.replace('A->','g_0141c5d8_.m_8->')+' } '+s[j:])
go('00ac076c',V,'u2_00ac076c.cpp')
