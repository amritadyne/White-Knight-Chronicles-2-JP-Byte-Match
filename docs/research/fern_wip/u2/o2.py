exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
h='struct Bs { u32 m_0; int m_4; u32 m_8, m_12; int m_16, m_20, m_24; };\n'
O=[]
K=((-21555&0xffff)<<16)|48314
CK='static inline int chk(Bs* s, u32 n) { if (s->m_0 != %uu) return 5; if (s->m_24) return s->m_24; if (s->m_8 <= s->m_12 || !s->m_12) return 2; if (s->m_8 - s->m_12 < n) return 8; return 0; }\n'%K
CK2='static inline int chk(Bs* s, u32 n) { int r; if (s->m_0 != %uu) r = 5; else if (s->m_24) r = s->m_24; else if (s->m_8 <= s->m_12 || !s->m_12) r = 2; else if (s->m_8 - s->m_12 < n) r = 8; else r = 0; return r; }\n'%K
ER='static inline u32 er(Bs* s, int e) { s->m_24 = e; return 0; }\n'
B='if (s->m_16 == 1) { if (*v > 0x7ffe) %s if (*v > 127) { *(u8*)s->m_12 = (*v >> 8) | 128; s->m_12++; } *(u8*)s->m_12 = *v; } else if (s->m_16 == 2) { *v = *(u8*)s->m_12; if (*v & 128) { s->m_12++; *v = (*v << 8) & 0x7f00; *v |= *(u8*)s->m_12; } if (*v > 0x7ffe) %s } s->m_12++; return 1;'
for ck in (CK,CK2):
 for a,e in (('int e = chk(s, 2); if (e) { s->m_24 = e; return 0; } ','{ s->m_24 = 2; return 0; }'),('int e = chk(s, 2); if (e) return er(s, e); ','return er(s, 2);'),('int e = chk(s, 2); if (e) { er: s->m_24 = e; return 0; } ','{ e = 2; goto er; }'),('int e = chk(s, 2); if (!e) { ','{ s->m_24 = 2; return 0; }')):
  O.append((h+ck+ER,a+(B%(e,e) if 'if (!e)' not in a else B%(e,e)+' } s->m_24 = e; return 0;')))
A('00a410f8','Bs* s, u16* v','P2BsPt',O,'u32',1200)
