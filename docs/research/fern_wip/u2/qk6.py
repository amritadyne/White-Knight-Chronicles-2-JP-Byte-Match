exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
T='#define TRAP __asm__ volatile ("tw 31,1,1")\n'
O=[]
h='struct Pz { u32 a, b; };\nstruct Nc { u16 a; s8 b; u8 c; u8 d; s8 e; u8 f, g; s8 h[4]; float m_12, m_16, m_20, m_24, m_28, m_32, m_36, m_40, m_44, m_48; Pz m_52, m_60; };\nstatic inline void st(float* q, float x, float y, float z, float w) { q[0] = x; q[1] = y; q[2] = z; q[3] = w; }\nstatic inline void su(float* q, float x) { q[0] = x; q[1] = x; q[2] = x; q[3] = x; }\n'
P0='Pz* q = &p->m_52; q->a = 0; q->b = 0; Pz* r = &p->m_60; ZZ '
F1='p->m_12 = x; p->m_16 = x; p->m_20 = x; p->m_24 = x; p->m_28 = x; p->m_32 = x; p->m_36 = x; p->m_40 = x;'
F2='p->m_24 = x; p->m_20 = x; p->m_16 = x; p->m_12 = x; p->m_40 = x; p->m_36 = x; p->m_32 = x; p->m_28 = x;'
F3='su(&p->m_12, x); su(&p->m_28, x);'
R1='p->c = 1; p->d = 4; p->e = -1; p->f = 0; p->g = 0; p->h[0] = -128; p->h[1] = -128; p->h[2] = -128; p->h[3] = -128;'
R2='p->c = 1; p->h[0] = -128; p->d = 4; p->e = -1; p->g = 0; p->f = 0; p->h[3] = -128; p->h[2] = -128; p->h[1] = -128;'
R3='p->h[3] = -128; p->h[2] = -128; p->h[1] = -128; p->h[0] = -128; p->g = 0; p->f = 0; p->e = -1; p->d = 4; p->c = 1;'
for zz in ('r->b = 0; r->a = 0;','r->a = 0; r->b = 0;'):
 for f in (F1,F2,F3):
  for r in (R1,R2,R3):
   for x0 in (0,1):
     x='float x = 0.0f; '
     O.append((h,(x if x0 else '')+P0.replace('ZZ',zz)+('' if x0 else x)+'p->a = 0; '+f+' p->b = -1; if (p->m_48 == 0) x = 1.0f; p->m_44 = x; '+r))
A('00b24eac','Nc* p','P2Nc',O,'void',900)
O=[]
h=T+'''struct Bk { u8 a[2]; u8 m_2; u8 m_3; char z[12]; u32 m_16; };
static void __attribute__((noinline)) stub_00b26bd0(void*, int, void*, void*) { __asm__ volatile ("" : : : "memory"); }
'''
c='''void* s = (void*)(q + p->m_16); switch (p->m_2) { case 12: case 17: stub_00b26bd0(d, 1, s, e); break; case 9: case 18: stub_00b26bd0(d, 2, s, e); break; case 5: stub_00b26bd0(d, 3, s, e); break; default: TRAP; break; }'''
O.append((h,c)); O.append((h,c.replace('void* s = (void*)(q + p->m_16);','void* s = (char*)q + p->m_16;')))
O.append((h,'void* s = (void*)(q + p->m_16); switch (p->m_2) { default: TRAP; break; case 12: case 17: stub_00b26bd0(d, 1, s, e); break; case 9: case 18: stub_00b26bd0(d, 2, s, e); break; case 5: stub_00b26bd0(d, 3, s, e); break; }'))
A('00b26e04','Bk* p, u32 q, void* e, void* d','P2BkjPvS1_',O,'void',900)
h=T+'''struct Ob { char z[768]; u32 m_768; char y[8]; u16 m_780; u8 m_782; u8 m_783; }; struct Pl { u32 m_0, m_4, m_8; Ob* m_12; u16 m_16; };
'''
O=[]
for l in ('u32 i = 0; for (; i < p->m_0; i++) if (!p->m_12[i].m_782) goto ok; TRAP; ok:','u32 i; for (i = 0; i < p->m_0; i++) if (p->m_12[i].m_782 == 0) break; if (i == p->m_0) TRAP;','u32 i; for (i = 0; i < p->m_0; i++) if (p->m_12[i].m_782 == 0) goto ok; TRAP; ok:'):
 for b in ('Ob* o = &p->m_12[i]; o->m_780 = 0; o->m_782 = 1; o->m_768 = 0; o->m_780 = p->m_16++; if (p->m_16 == 0) p->m_16 = 1; return i;','Ob* o = &p->m_12[i]; o->m_780 = 0; o->m_768 = 0; o->m_782 = 1; o->m_780 = p->m_16; p->m_16++; if (p->m_16 == 0) p->m_16 = 1; return i;'):
  O.append((h,l+' '+b))
A('00b2a000','Pl* p','P2Pl',O,'u32',900)
O=[]
for b in ('u32 i = *h >> 16; u32 g = *h & 0xffff; if (i >= p->m_0) TRAP; if (p->m_12[i].m_780 != g) { TRAP; i = p->m_0; } if (i >= p->m_0) TRAP;',):
 pass
b1='u32 h = *hp; u32 i = h >> 16; if (i >= p->m_0) TRAP; if (p->m_12[i].m_780 != (h & 0xffff)) { TRAP; i = p->m_0; } if (i >= p->m_0) { TRAP; i = p->m_0; } Ob* o = &p->m_12[i]; o->m_782 = 0; o->m_780 = 0; o->m_768 = 0; *hp = 0;'
b2='u32 i = ix(p, *hp); Ob* o; if (i < p->m_0) o = &p->m_12[i]; else { TRAP; o = &p->m_12[p->m_0]; } o->m_782 = 0; o->m_780 = 0; o->m_768 = 0; *hp = 0;'
hx=h+'static inline Ob* at(Pl* p, u32 i) { if (i >= p->m_0) TRAP; return &p->m_12[i]; }\nstatic inline u32 ix(Pl* p, u32 h) { u32 i = h >> 16; if (at(p, i)->m_780 != (h & 0xffff)) { TRAP; return p->m_0; } return i; }\n'
b3='Ob* o = at(p, ix(p, *hp)); o->m_782 = 0; o->m_780 = 0; o->m_768 = 0; *hp = 0;'
b4='u32 i = ix(p, *hp); Ob* o = at(p, i); o->m_782 = 0; o->m_768 = 0; o->m_780 = 0; *hp = 0;'
for b in (b1,b2,b3,b4): O.append((hx,b)); O.append((hx.replace('u16 m_780; u8 m_782;','u16 m_780; bool m_782;'),b))
A('00b2a0f8','Pl* p, u32* hp','P2PlPj',O,'void',900)
