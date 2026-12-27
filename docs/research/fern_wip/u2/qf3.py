exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
h='struct Pr { char* a; char* b; }; struct Tx { VV u32 m_0; u32 m_4, m_8, m_12, m_16, m_20, m_24, m_28, m_32, m_36, m_40; float m_44; char* m_48; Pr m_52; }; extern "C" { void fn_00b2dde8(ARG); extern u32 g_01366998_[]; extern u32 g_01366968_[]; }\nstatic inline void z(Pr* p) { p->a = 0; p->b = 0; }\nstatic inline void z3(Pr* p) { p->b = 0; p->a = 0; }\n'
V='p->m_0 = (u32)g_01366968_; p->m_0 = (u32)g_01366998_; '
Y=['p->m_48 = 0;','p->m_44 = -1.5f;','p->m_36 = 6;','p->m_40 = 2;']
T=['p->m_8 = 1; p->m_12 = 1; p->m_16 = 1; p->m_20 = 0; p->m_24 = 0; p->m_28 = 0; p->m_32 = 0; p->m_36 = 6; p->m_40 = 2; p->m_44 = -1.5f; p->m_48 = 0;','p->m_48 = 0; p->m_36 = 6; p->m_44 = -1.5f; p->m_40 = 2; p->m_16 = 1; p->m_32 = 0; p->m_8 = 1; p->m_12 = 1; p->m_20 = 0; p->m_24 = 0; p->m_28 = 0;','p->m_48 = 0; p->m_8 = 1; p->m_12 = 1; p->m_20 = 0; p->m_24 = 0; p->m_28 = 0; p->m_36 = 6; p->m_44 = -1.5f; p->m_16 = 1; p->m_32 = 0; p->m_40 = 2;']
for vv in ('volatile',''):
 for arg in ('void*','u32'):
  for t in T:
   for a in ('Tx* q = p; fn_00b2dde8(%s); %sz(&q->m_52); %s','Tx* q = p; fn_00b2dde8(%s); %sz3(&q->m_52); %s','fn_00b2dde8(%s); %sz(&p->m_52); %s'):
    O.append((h.replace('VV',vv).replace('ARG',arg),a%('p' if arg=='void*' else '(u32)p',V,t)))
A('00b0c440','Tx* p','P2Tx',O,'void',900)
