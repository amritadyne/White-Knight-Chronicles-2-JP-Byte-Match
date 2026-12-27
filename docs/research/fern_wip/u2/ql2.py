exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
T='#define TRAP __asm__ volatile ("tw 31,1,1")\n'
O=[]
h=T+'''struct Bk { u8 a[2]; u8 m_2; u8 m_3; char z[12]; u32 m_16; };
static void __attribute__((noinline)) stub_00b26bd0(void*, int, void*, void*) { __asm__ volatile ("" : : : "memory"); }
template<int N> static inline void g(void* d, void* s, void* e) { stub_00b26bd0(d, N, s, e); }
'''
A1='case 12: case 17: stub_00b26bd0(d, 1, s, e); END;';A2='case 9: case 18: stub_00b26bd0(d, 2, s, e); END;';A3='case 5: stub_00b26bd0(d, 3, s, e); END;'
B='case 6: case 7: case 8: case 10: case 11: case 13: case 14: case 15: case 16:'
for o in ((A1,A2,A3),(A3,A2,A1),(A2,A1,A3)):
 for e in ('break','return'):
  for d in ('%s default: TRAP; break;','%s default: TRAP; return;','%s '+B+' TRAP; break; default: TRAP; break;','%s '+B+' default: TRAP;',B+' TRAP; break; %s default: TRAP; break;','default: TRAP; break; %s'):
   O.append((h,'void* s = (void*)(q + p->m_16); switch (p->m_2) { %s }'%(d%' '.join(o)).replace('END',e)))
 O.append((h,'void* s = (void*)(q + p->m_16); int k; switch (p->m_2) { case 12: case 17: k = 1; break; case 9: case 18: k = 2; break; case 5: k = 3; break; default: TRAP; return; } stub_00b26bd0(d, k, s, e);'))
 O.append((h,'void* s = (void*)(q + p->m_16); int k; switch (p->m_2) { case 5: k = 3; break; case 9: case 18: k = 2; break; case 12: case 17: k = 1; break; default: TRAP; return; } stub_00b26bd0(d, k, s, e);'))
A('00b26e04','Bk* p, u32 q, void* e, void* d','P2BkjPvS1_',O,'void',500)
h=T+'''struct Ob { char z[768]; u32 m_768; char y[8]; u16 m_780; u8 m_782; u8 m_783; }; struct Pl { u32 m_0, m_4, m_8; Ob* m_12; u16 m_16; };
'''
O=[]
ST='Ob* o = p->m_12 + i; o->m_780 = 0; o->m_782 = 1; o->m_768 = 0; o->m_780 = p->m_16; p->m_16++; if (p->m_16 == 0) p->m_16 = 1; return i;'
for tail in (ST,ST.replace('p->m_16++;','p->m_16 = p->m_16 + 1;'),ST.replace('Ob* o = p->m_12 + i;','Ob* o = (Ob*)((char*)p->m_12 + i * 784);'),ST.replace('o->m_782 = 1; o->m_768 = 0;','o->m_768 = 0; o->m_782 = 1;')):
 for l in ('u32 i; for (i = 0; i < p->m_0; i++) { if (!p->m_12[i].m_782) goto ok; } TRAP; ok:','u32 n = p->m_0; u32 i; for (i = 0; i < n; i++) { if (!p->m_12[i].m_782) goto ok; } TRAP; ok:','Ob* t = p->m_12; u32 i; for (i = 0; i < p->m_0; i++) { if (!t[i].m_782) goto ok; } TRAP; ok:','u32 i = 0; while (i < p->m_0 && p->m_12[i].m_782) i++; if (i >= p->m_0) TRAP;'):
  O.append((h,l+' '+tail)); O.append((h+'static inline u32 fr(Pl* p) { u32 i; for (i = 0; i < p->m_0; i++) if (!p->m_12[i].m_782) return i; TRAP; return i; }\n','u32 i = fr(p); '+tail))
A('00b2a000','Pl* p','P2Pl',O,'u32',900)
