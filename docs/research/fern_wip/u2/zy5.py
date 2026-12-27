from alt import *
s=src('00a4db34'); m=re.search(r'while \(b->m_64 > 4096\) \{.*?pop\(b\); \}',s); print(m[0])
E='Bf::E* e = b->m_0 + b->m_68; e--;'; D='u32 d = b->m_64 - 4096;'
L=[]
for x in (E+' '+D,D+' '+E):
  L+=['while (b->m_64 > 4096) { %s if (e->b < d) pop(b); else { e->b -= d; b->m_64 -= d; break; } }'%x,
  'while (b->m_64 > 4096) { %s if (e->b < d) { pop(b); continue; } e->b -= d; b->m_64 -= d; break; }'%x,
  'while (b->m_64 > 4096) { %s if (d <= e->b) { e->b -= d; b->m_64 -= d; break; } b->m_68--; b->m_64 -= b->m_0[b->m_68].b; }'%x,
  'while (b->m_64 > 4096) { %s if (e->b < d) { b->m_68--; b->m_64 -= b->m_0[b->m_68].b; } else { e->b -= d; b->m_64 -= d; break; } }'%x,
  'while (b->m_64 > 4096) { %s if (d > e->b) { b->m_68--; b->m_64 -= b->m_0[b->m_68].b; } else { e->b -= d; b->m_64 -= d; break; } }'%x,
  'while (b->m_64 > 4096) { %s if (e->b >= d) { sh(b, e, d); break; } pop(b); }'%x,
  'while (b->m_64 > 4096) { %s if (e->b >= d) { e->b -= d; b->m_64 -= d; goto dn; } pop(b); } dn:'%x,
  'while (b->m_64 > 4096) { u32 d = b->m_64 - 4096; if (last(b)->b >= d) { last(b)->b -= d; b->m_64 -= d; break; } pop(b); }',
  'while (b->m_64 > 4096) { u32 d = b->m_64 - 4096; if (last(b)->b >= d) { cut(b, d); break; } pop(b); }',
  'while (b->m_64 > 4096) { u32 d = b->m_64 - 4096; if (last(b)->b < d) { pop(b); } else { cut(b, d); break; } }',
  'while (b->m_64 > 4096) { u32 d = b->m_64 - 4096; Bf::E* e = last(b); if (e->b >= d) { e->b -= d; b->m_64 -= d; break; } pop(b); }']
H='static inline void sh(Bf* b, Bf::E* e, u32 d) { e->b -= d; b->m_64 -= d; }\nstatic inline Bf::E* last(Bf* b) { return b->m_0 + b->m_68 - 1; }\nstatic inline void cut(Bf* b, u32 d) { last(b)->b -= d; b->m_64 -= d; }\n'
s=s.replace('static inline void pop',H+'static inline void pop')
run('00a4db34',[s.replace(m[0],x) for x in L],700)
