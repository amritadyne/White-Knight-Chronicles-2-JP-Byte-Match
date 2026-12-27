exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
T='#define TRAP __asm__ volatile ("tw 31,1,1")\n'
O=[]
h='struct Nc { u16 a; s8 b; u8 c; u8 d; s8 e; u8 f, g; s8 h[4]; float m_12, m_16, m_20, m_24, m_28, m_32, m_36, m_40, m_44, m_48; Pz m_52, m_60; };\n'
for pz in ('struct Pz { u32 a, b; };','struct Pz { void* a; u32 b; };'):
 b='p->a = 0; p->b = -1; p->c = 1; p->d = 4; p->e = -1; p->f = 0; p->g = 0; p->h[0] = -128; p->h[1] = -128; p->h[2] = -128; p->h[3] = -128; p->m_12 = 0; p->m_16 = 0; p->m_20 = 0; p->m_24 = 0; p->m_28 = 0; p->m_32 = 0; p->m_36 = 0; p->m_40 = 0; p->m_44 = p->m_48 != 0 ? 0.0f : 1.0f;'
 for x in ('p->m_44 = p->m_48 != 0 ? 0.0f : 1.0f;','p->m_44 = p->m_48 == 0 ? 1.0f : 0.0f;'):
  for z in ('Pz* q = &p->m_52; q->a = 0; q->b = 0; Pz* r = &p->m_60; r->b = 0; r->a = 0;','Pz* q = &p->m_52; q->a = 0; q->b = 0; Pz* r = &p->m_60; r->a = 0; r->b = 0;'):
    O.append((pz+'\n'+h,z+' '+b.replace('p->m_44 = p->m_48 != 0 ? 0.0f : 1.0f;',x)))
    O.append((pz+'\n'+h,z+' '+x+' '+b.replace('p->m_44 = p->m_48 != 0 ? 0.0f : 1.0f;','')))
A('00b24eac','Nc* p','P2Nc',O,'void',900)
O=[]
h=T+'''struct Hd { u32 m_0; u16 m_4, m_6; u32 m_8, m_12, m_16; u8 m_20; }; extern "C" { u32 fn_00b26bd0(void*, int, void*, void*); }
struct Bk { u8 a[2]; u8 m_2; u8 m_3; char z[12]; u32 m_16; };
'''
for ca in ('case 14: case 5: S1; break; case 9: case 18: S2; break;',):
 pass
for r in ('u32','void'):
 pr=h.replace('u32 fn_00b26bd0','void fn_00b26bd0')
 c='''void* s = (void*)(q + p->m_16); switch (p->m_2) { case 5: fn_00b26bd0(d, 3, s, e); break; case 6: case 7: case 8: case 10: case 11: case 13: case 14: case 15: case 16: TRAP; break; case 12: case 17: fn_00b26bd0(d, 1, s, e); break; case 9: case 18: fn_00b26bd0(d, 2, s, e); break; default: TRAP; break; }'''
 O.append((pr,c)); O.append((pr,c.replace('case 6: case 7: case 8: case 10: case 11: case 13: case 14: case 15: case 16: TRAP; break; ','')))
 O.append((pr,c.replace('void* s = (void*)(q + p->m_16);','void* s = (char*)q + p->m_16;')))
A('00b26e04','Bk* p, u32 q, void* e, void* d','P2BkjPvS1_',O,'void',900)
