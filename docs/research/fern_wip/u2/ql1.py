import sys
if sys.argv[1]=='1':
  from clm import *
  s=open(S+'/keep/hj_00b24eac.cpp').read(); m=re.search(r'\{ (Pz\* q.*|float x.*) \}\n// as',s)
  pre='Pz* q = &p->m_52; Pz* r = &p->m_60; float x = 0.0f; '
  st=['q->a = 0;','q->b = 0;','r->b = 0;','r->a = 0;','p->a = 0;']+['p->m_%d = x;'%k for k in (24,20,16)]+['p->b = -1;']+['p->m_%d = x;'%k for k in (12,40,36,32,28)]+['if (p->m_48 == 0) x = 1.0f; p->m_44 = x;']+['p->c = 1;','p->h[0] = -128;','p->d = 4;','p->e = -1;','p->g = 0;','p->f = 0;','p->h[3] = -128;','p->h[2] = -128;','p->h[1] = -128;']
  tp=s.replace(m[1],pre+'@@')
  b,z=climb('00b24eac',tp,st,14,w=700); open(S+('/keep/hw_%s.cpp' if b else '/gm/u2_%s.cpp')%'00b24eac','w').write(z)
else:
 exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
 T='#define TRAP __asm__ volatile ("tw 31,1,1")\n'
 O=[]
 h=T+'''struct Bk { u8 a[2]; u8 m_2; u8 m_3; char z[12]; u32 m_16; };
static void __attribute__((noinline)) stub_00b26bd0(void*, int, void*, void*) { __asm__ volatile ("" : : : "memory"); }
'''
 A1='case 12: case 17: stub_00b26bd0(d, 1, s, e); break;';A2='case 9: case 18: stub_00b26bd0(d, 2, s, e); break;';A3='case 5: stub_00b26bd0(d, 3, s, e); break;'
 for o in itertools.permutations((A1,A2,A3)) if 'itertools' in globals() else __import__('itertools').permutations((A1,A2,A3)):
   O.append((h,'void* s = (void*)(q + p->m_16); switch (p->m_2) { %s default: TRAP; break; }'%' '.join(o)))
 A('00b26e04','Bk* p, u32 q, void* e, void* d','P2BkjPvS1_',O,'void',900)
 h=T+'''struct Ob { char z[768]; u32 m_768; char y[8]; u16 m_780; u8 m_782; u8 m_783; }; struct Pl { u32 m_0, m_4, m_8; Ob* m_12; u16 m_16; };
static inline Ob* a1(Pl* p, u32 i) { if (i >= p->m_0) TRAP; return &p->m_12[i]; }
static inline bool ok(Pl* p, u32 i) { return i < p->m_0; }
'''
 O=[]
 for a in ('u32 h = *hp; u32 i = h >> 16; u32 n = p->m_0; bool k = i < n; if (!k) TRAP; Ob* t = p->m_12; u32 j; if (t[i].m_780 == (h & 0xffff)) { if (k) j = i; else { j = i; TRAP; } } else { TRAP; j = n; } E','u32 h = *hp; u32 i = h >> 16; u32 n = p->m_0; if (i >= n) TRAP; Ob* t = p->m_12; if (t[i].m_780 != (h & 0xffff)) { TRAP; i = n; } else if (i >= n) TRAP; E','u32 h = *hp; u32 i = h >> 16; u32 n = p->m_0; if (i >= n) TRAP; Ob* t = p->m_12; Ob* o = &t[i]; if (o->m_780 != (h & 0xffff)) { TRAP; o = &t[n]; } else if (i >= n) { TRAP; o = &t[i]; } F','u32 h = *hp; u32 i = h >> 16; u32 n = p->m_0; if (i >= n) TRAP; Ob* t = p->m_12; Ob* o = &t[i]; if (o->m_780 == (h & 0xffff)) { if (i < n) goto g; n = i; } TRAP; o = &t[n]; g: F'):
  for f in ('o->m_782 = 0; o->m_780 = 0; o->m_768 = 0; *hp = 0;','o->m_782 = 0; o->m_768 = 0; o->m_780 = 0; *hp = 0;','o->m_768 = 0; o->m_780 = 0; o->m_782 = 0; *hp = 0;'):
   O.append((h,a.replace('E','Ob* o = &t[%s]; F'%('j' if 'j;' in a else 'i')).replace('F',f)))
 A('00b2a0f8','Pl* p, u32* hp','P2PlPj',O,'void',900)
