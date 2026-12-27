from alt import *
C0='if (s->m_0 != 0xABCDBCBA) ER(5) if (s->m_24) ER(s->m_24) if (s->m_8 <= s->m_12) ER(2) '
def ser(a,t,w,n,dr):
    c='int r = -1; if (s->m_16 == 1) r = %s; else if (s->m_16 == 2) r = %s; if (r) ER(0) s->m_12 += %d; return 1;'%(w[0],w[1],n)
    f='u32 f(St* s, %s* v) { '%t
    run(a,bodies(a,[f+C0+'if (s->m_12) { if (s->m_8 - s->m_12 < %d) ER(8) %s } ER(2) }'%(n,c),
     f+C0+'if (s->m_12) { if (s->m_8 - s->m_12 >= %d) { %s } ER(8) } ER(2) }'%(n,c),
     f+C0+'if (s->m_12) { if (s->m_8 - s->m_12 >= %d) { %s } else ER(8) } else ER(2) }'%(n,c),
     f+C0+'if (!s->m_12) goto b2; if (s->m_8 - s->m_12 < %d) ER(8) %s b2: ER(2) }'%(n,c),
     f+'if (s->m_0 != 0xABCDBCBA) ER(5) if (s->m_24) ER(s->m_24) if (s->m_8 > s->m_12 && s->m_12) { if (s->m_8 - s->m_12 < %d) ER(8) %s } ER(2) }'%(n,c),
     f+'if (s->m_0 != 0xABCDBCBA) ER(5) if (s->m_24) ER(s->m_24) if (s->m_8 > s->m_12) { if (s->m_12) { if (s->m_8 - s->m_12 < %d) ER(8) %s } } ER(2) }'%(n,c)]))
ser('00a4163c','int',('fn_00a40210((void*)s->m_12, *v)','fn_00a40248((void*)s->m_12, v)'),4,0)
ser('00a4176c','s16',('fn_00a40158((void*)s->m_12, *v)','fn_00a4017c((void*)s->m_12, v)'),2,0)
s=src('00a4189c'); print(re.findall(r'[^\n;]*fn_00a400[de][^;]*;',s)[:2])
ser('00a4189c','s8',('fn_00a400d0((void*)s->m_12, *v)','fn_00a400ec((void*)s->m_12, v)'),1,0)
for a in ('00a41c68',):
  L=['if (g_015346b8_.m_24 < k) return 1003;','if (!(k <= g_015346b8_.m_24)) return 1003;','u32 l = g_015346b8_.m_24; if (k > l) return 1003;','if ((int)k > (int)g_015346b8_.m_24) return 1003;']
  s=src(a); run(a,[s.replace('if (k > g_015346b8_.m_24) return 1003;',x) for x in L])
s=src('00a3eed0'); run('00a3eed0',bodies('00a3eed0',['Nd* f(int k) { Nd* h = g_014313c4_[0]->m_0; Nd* n = h; while (n && n->m_16 != k) n = nx(n, h); return n; }','Nd* f(int k) { Nd* n = g_014313c4_[0]->m_0; while (n) { if (n->m_16 == k) break; n = nx(n, g_014313c4_[0]->m_0); } return n; }','Nd* f(int k) { Nd* n = g_014313c4_[0]->m_0; for (; n; n = nx(n, g_014313c4_[0]->m_0)) if (n->m_16 == k) return n; return n; }'],pre='static inline Nd* nx(Nd* n, Nd* h) { Nd* m = n->m_4; if (m == h) return 0; return m; }\n'))
s=src('00a2fed8'); run('00a2fed8',[s.replace('int (*m_60)','void (*m_60)'),s.replace('int (*m_60)','void (*m_60)').replace('if (c) g_01531668_->m_60(a, b); else g_01531668_->m_100(a, b);','if (!c) g_01531668_->m_100(a, b); else g_01531668_->m_60(a, b);'),s.replace('int (*m_60)','void* (*m_60)'),s.replace('void (*m_100)','int (*m_100)'),s.replace('int c)','void* c)').replace('P','P'),s.replace('if (c)','if (c != 0)').replace('int (*m_60)(u32, u32)','void (*m_60)(u32, u32)').replace('void (*m_100)(u32, u32)','int (*m_100)(u32, u32)')])
