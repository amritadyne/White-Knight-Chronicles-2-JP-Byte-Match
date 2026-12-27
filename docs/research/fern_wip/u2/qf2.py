exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
h='struct Pr { u32 a, b; INL }; struct Tx { volatile u32 m_0; u32 m_4, m_8, m_12, m_16, m_20, m_24, m_28, m_32, m_36, m_40; float m_44; u32 m_48; Pr m_52; }; extern "C" { void fn_00b2dde8(void*); extern u32 g_01366998_[]; extern u32 g_01366968_[]; }\nstatic inline void z(Pr* p) { p->a = 0; p->b = 0; }\nstatic inline void z2(u32* p) { p[0] = 0; p[1] = 0; }\n'
V='p->m_0 = (u32)g_01366968_; p->m_0 = (u32)g_01366998_; '
T=['p->m_8 = 1; p->m_12 = 1; p->m_16 = 1; p->m_20 = 0; p->m_24 = 0; p->m_28 = 0; p->m_32 = 0; p->m_36 = 6; p->m_40 = 2; p->m_44 = -1.5f; p->m_48 = 0;','p->m_48 = 0; p->m_36 = 6; p->m_44 = -1.5f; p->m_40 = 2; p->m_16 = 1; p->m_32 = 0; p->m_8 = 1; p->m_12 = 1; p->m_20 = 0; p->m_24 = 0; p->m_28 = 0;','p->m_48 = 0; p->m_44 = -1.5f; p->m_36 = 6; p->m_40 = 2; p->m_32 = 0; p->m_16 = 1; p->m_8 = 1; p->m_12 = 1; p->m_20 = 0; p->m_24 = 0; p->m_28 = 0;']
for t in T:
 for z in ('z(&q->m_52);','z2((u32*)((char*)q + 52));','Pr* r = &q->m_52; r->a = 0; r->b = 0;'):
  for a in ('Tx* q = p; fn_00b2dde8(p); %s%s %s'%(V,z,t),'Tx* q = p; fn_00b2dde8(p); %s%s %s'%(V,z,t.replace('p->m_48 = 0;',z.replace('q->','q->')+' p->m_48 = 0;') if 0 else t),'fn_00b2dde8(p); Tx* q = p; %s%s %s'%(V,z,t)):
   O.append((h.replace('INL',''),a))
A('00b0c440','Tx* p','P2Tx',O,'void',900)
