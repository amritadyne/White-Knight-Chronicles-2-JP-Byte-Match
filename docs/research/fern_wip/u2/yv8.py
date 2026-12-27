exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
RQ='struct Rq { s8 a, b, c, d; int y; s64 v[4]; }; typedef void (*Cb)(u32, int, s64); struct Sl { u32 m_0; int m_4, m_8; int y; Rq m_16; Cb m_56; int w; };\n'
h=RQ+'struct Qu; struct En { int z; Qu* m_4; char x[64]; }; struct Gg { int z; En* m_4; }; extern "C" { extern Gg g_0153d1c0_; s64 fn_00aabf70(int, int, Rq*); Sl* fn_00aaec08(Qu*, int); void fn_00aaee4c(Qu*); }\n'
for st in (stub('int','stub_00aabf2c','int'),'extern "C" int fn_00aabf2c(int);\n'):
 x='stub' if 'static' in st else 'fn'
 for q in ('Sl* s = fn_00aaec08(e->m_4, c);','Qu* q = e->m_4; Sl* s = fn_00aaec08(q, c);'):
  for cp in ('s->m_16 = *p;',):
   for t in ('if (%s_00aabf2c(a)) { s64 r = fn_00aabf70(a, d, p); if (cb) cb(k, d, r); } else { En* e = &g_0153d1c0_.m_4[b]; %s s->m_0 = k; s->m_4 = a; s->m_8 = d; %s s->m_56 = cb; fn_00aaee4c(e->m_4); }','if (!%s_00aabf2c(a)) { En* e = &g_0153d1c0_.m_4[b]; %s s->m_0 = k; s->m_4 = a; s->m_8 = d; %s s->m_56 = cb; fn_00aaee4c(e->m_4); return; } s64 r = fn_00aabf70(a, d, p); if (cb) cb(k, d, r);'):
    O.append((h+st,'p->a = a; p->b = b; p->c = c; p->d = d; '+t%(x,q,cp)))
A('00ab0d38','u32 k, int a, int b, int c, int d, Rq* p, Cb cb','jiiiiP2RqPFvjixE',O,'void',900)
O=[]
fs='00aaf2f4 00aae83c 00aae880'.split()
h=RQ+'struct Qu; struct Th { int z; Qu* m_4; Sl m_8; }; extern "C" { s64 fn_00aabf70(int, int, Rq*); Sl* fn_00aaecdc(Qu*); void fn_00aac14c(int); '+' '.join('void fn_%s(Qu*);'%x for x in fs)+' }\n'
for lp in ('while (Sl* p = fn_00aaecdc(t->m_4)) { %s } return 1;','for (;;) { Sl* p = fn_00aaecdc(t->m_4); if (!p) return 1; %s }'):
 for r in ('s64 r = -1; if (t->m_8.m_0) r = fn_00aabf70(t->m_8.m_4, t->m_8.m_8, &t->m_8.m_16);','s64 r = t->m_8.m_0 ? fn_00aabf70(t->m_8.m_4, t->m_8.m_8, &t->m_8.m_16) : -1;'):
  O.append((h,lp%('t->m_8 = *p; fn_00aaf2f4(t->m_4); fn_00aac14c(t->m_8.m_4); %s if (t->m_8.m_56) t->m_8.m_56(t->m_8.m_0, t->m_8.m_8, r); fn_00aae83c(t->m_4); __builtin_memset(&t->m_8, 0, 64); fn_00aae880(t->m_4);'%r)))
A('00ab1400','Th* t','P2Th',O,'int',900)
