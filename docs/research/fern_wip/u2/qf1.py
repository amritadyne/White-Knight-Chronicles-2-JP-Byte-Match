exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='struct Pr { u32 a, b; }; struct Tx { VV u32 m_0; u32 m_4, m_8, m_12, m_16, m_20, m_24, m_28, m_32, m_36, m_40; float m_44; u32 m_48; Pr m_52; }; extern "C" { void fn_00b2dde8(void*); extern u32 g_01366998_[]; extern u32 g_01366968_[]; }\nstatic inline void z(Pr* p) { p->a = 0; p->b = 0; }\nstatic inline void z2(Pr* p) { p->b = 0; p->a = 0; }\n'
M=['p->m_36 = 6;','p->m_44 = -1.5f;','p->m_16 = 1; p->m_32 = 0; p->m_40 = 2; p->m_8 = 1; p->m_12 = 1; p->m_20 = 0; p->m_24 = 0; p->m_28 = 0;']
for vv in ('','volatile'):
 for zz in ('z(&p->m_52);','z2(&p->m_52);','p->m_52.a = 0; p->m_52.b = 0;'):
  for od in ('p->m_0 = (u32)g_01366968_; p->m_0 = (u32)g_01366998_; Z p->m_48 = 0; p->m_36 = 6; p->m_44 = -1.5f; p->m_40 = 2; p->m_16 = 1; p->m_32 = 0; p->m_8 = 1; p->m_12 = 1; p->m_20 = 0; p->m_24 = 0; p->m_28 = 0;','p->m_0 = (u32)g_01366968_; p->m_0 = (u32)g_01366998_; Z p->m_48 = 0; p->m_8 = 1; p->m_12 = 1; p->m_16 = 1; p->m_20 = 0; p->m_24 = 0; p->m_28 = 0; p->m_32 = 0; p->m_36 = 6; p->m_40 = 2; p->m_44 = -1.5f;','p->m_0 = (u32)g_01366968_; p->m_0 = (u32)g_01366998_; p->m_48 = 0; Z p->m_8 = 1; p->m_12 = 1; p->m_16 = 1; p->m_20 = 0; p->m_24 = 0; p->m_28 = 0; p->m_32 = 0; p->m_36 = 6; p->m_40 = 2; p->m_44 = -1.5f;'):
   O.append((h.replace('VV',vv),'fn_00b2dde8(p); '+od.replace('Z',zz)))
A('00b0c440','Tx* p','P2Tx',O,'void',900)
