exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='struct At { int a, b, c; int y; s64 d; int e; void st(const At& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; } void s2(const At& o) { a = o.a; d = o.d; e = o.e; b = o.b; c = o.c; } void s3(const At& o) { a = o.a; d = o.d; b = o.b; c = o.c; e = o.e; } void s4(const At& o) { d = o.d; a = o.a; e = o.e; b = o.b; c = o.c; } }; extern "C" { extern const At g_0153d210_; void fn_00ab6c68(void*); void fn_00c5f30c(void*); }\nstruct Tk { int m_0; u32 m_4; int m_8, m_12; At m_16; void* m_48; int m_52; s64 m_56, m_64, m_72; int m_80, m_84; };\n'
P1='void* w = &p->m_48; ((int*)w)[1] = 0; ((int*)w)[0] = 0;'
for fn1 in ('fn_00c5f30c','stub_00c5f30c'):
 for st in ('st','s2','s3','s4'):
  for z in ('p->m_8 = 0; p->m_12 = 0; Np p->m_56 = 0; p->m_64 = 0; p->m_72 = 0; p->m_80 = 0; p->m_84 = 0;','Np p->m_8 = 0; p->m_12 = 0; p->m_56 = 0; p->m_64 = 0; p->m_72 = 0; p->m_80 = 0; p->m_84 = 0;','p->m_84 = 0; Np p->m_8 = 0; p->m_12 = 0; p->m_56 = 0; p->m_64 = 0; p->m_72 = 0; p->m_80 = 0;'):
   hh=h+'struct Nq { void* a; int b; };\nstatic inline void np(Nq* n) { n->b = 0; n->a = 0; }\n'+(stub('void','stub_00c5f30c','void*') if 'stub' in fn1 else '')
   O.append((hh,'fn_00ab6c68(p); p->m_16.%s(g_0153d210_); %s %s(p); p->m_48 = q; p->m_4 = 0x66682020;'%(st,z.replace('Np','np((Nq*)&p->m_48);'),fn1)))
A('00ae2704','Tk* p, void* q','P2TkPv',O,'void',900)
