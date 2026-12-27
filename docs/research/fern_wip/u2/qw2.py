exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
h='extern "C" int fn_00b78d00(void*, u16*, u16*, u16*, u16*, float*, float*, float*, float*); struct Hh { u32 m_0; void* m_4; };\n'
for p in itertools.permutations(('u16 z;','u16 x;','u16 y;','u16 w;')):
  O.append((h,' '.join(p)+' float n, m; float v[4]; fn_00b78d00(h->m_4, &x, &y, &z, &w, &n, &m, v, v); *a = x; *b = y; *c = z; *d = w; *e = n; *g = m;'))
A('00b55a8c','Hh* h, u32* a, u32* b, u32* c, u32* d, float* e, float* g','P2HhPjS1_S1_S1_PfS2_',O,'void',600)
O=[]
def sw(val,out,cs,df): return 'switch (%s) { %s default: %s = %d; }'%(val,' '.join('case %d: %s = %d; break;'%(a,out,b) for a,b in cs),out,df)
for vo in ('','volatile '):
 for ty in ('u32','int'):
  h='struct Tx { char z[36]; %s%s m_36, m_40, m_44; char y[8]; u32 m_56, m_60, m_64; void ss(u32 a, u32 b, u32 c) { m_36 = a; m_40 = b; m_44 = c; } };\n'%(vo,ty)
  C=((2,2),(3,3),(4,4),(5,5))
  for st in ('t->m_36 = a; t->m_40 = b; t->m_44 = c; ','t->ss(a, b, c); '):
   O.append((h,st+' '.join(sw('t->m_%d'%i,'t->m_%d'%(i+20),C,1) for i in (36,40,44))))
   O.append((h,st+' '.join('{ u32 r; %s t->m_%d = r; }'%(sw('t->m_%d'%i,'r',C,1),i+20) for i in (36,40,44))))
   O.append((h,st+' '.join('{ int r = 1; switch (t->m_%d) { case 2: r = 2; break; case 3: r = 3; break; case 4: r = 4; break; case 5: r = 5; break; } t->m_%d = r; }'%(i,i+20) for i in (36,40,44))))
A('00b48040','Tx* t, u32 a, u32 b, u32 c','P2Txjjj',O,'void',500)
O=[]
for mi in ('u32','int'):
 h='''struct De { int m_0, m_4; u32 m_8; u8 m_12; u32 m_16, m_20; u16 m_24, m_26; u8 m_28, m_29; u16 m_30, m_32; };
struct Sf { u32 m_0, m_4, m_8, m_12; %s m_16, m_20; int m_24; u32 m_28, m_32; u8 m_36, m_37; };
extern "C" int fn_00b7ff60(De*, u32);
'''%mi
 for q1 in ('d.m_12','r'):
  for q2 in ('d.m_0','q'):
   a=sw('s->m_16',q1,((1,3),(2,4),(0,0)),5); b=sw('s->m_20',q2,((2,5),(4,2),(1,4)),1)
   if q1=='r': a='u8 r; '+a+' d.m_12 = r;'
   if q2=='q': b='int q; '+b+' d.m_0 = q;'
   for o in itertools.permutations(('d.m_29 = s->m_36;','d.m_28 = s->m_37;','d.m_16 = s->m_28;','d.m_20 = s->m_32;')):
    O.append((h,'De d; %s %s %s d.m_24 = s->m_8; d.m_26 = s->m_12; fn_00b7ff60(&d, 0); s->m_0 = d.m_30; s->m_4 = d.m_32; switch (d.m_4) { case 1: s->m_24 = 1; break; case 2: s->m_24 = 2; break; }'%(' '.join(o),a,b)))
A('00b47e14','Sf* s','P2Sf',O,'void',700)
O=[]
h='struct Tm { char z[16]; u32 m_16; char y[30]; u16 m_50; char x[12]; u32 m_64; u32 m_68; u32 m_72; };\n'
for st in ('u32* p = (u32*)((char*)t + t->m_64 + t->m_16);','char* c = (char*)t + t->m_64; c += t->m_16; u32* p = (u32*)c;','u32* p = (u32*)el(t, t->m_64);'):
 for f in ('static inline char* el(const Tm* t, int i) { char* c = (char*)t + i; c += t->m_16; return c; }\n',):
  for nn,mm in (('u16','t->m_50'),('int','t->m_50')):
   for lp in ('for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n;','if (n) { u16 i = 0; do { if (p[i] == id) return i; i++; } while (i != n); } return n;','u16 i; for (i = 0; i != n; i++) if (p[i] == id) return i; return i;'):
    for rr in ('','u16 r0 = n; '): O.append((h+f,'%s n = %s; %s%s %s'%(nn,mm,rr,st,lp if not rr else lp.replace('return n','return r0'))))
for sg in ('u32 id',): A('00b60a50','Tm* t, u32 id','P2Tmj',O,'int',500)
O=[]
for f in ('static inline char* el(const Tm* t, int i) { char* c = (char*)t + i; c += t->m_16; return c; }\n','static inline char* el(const Tm* t, u32 i) { char* c = (char*)t + i; return c + t->m_16; }\n'):
 h2=h+f+'extern "C" void fn_00bc8580(void*, const void*, u32);\nstatic inline u32 mn(u32 a, u32 b) { return a < b ? a : b; }\nstatic inline const u32& mr(const u32& a, const u32& b) { return b < a ? b : a; }\nstatic inline void cp(void* o, const void* s, u32 n) { fn_00bc8580(o, s, n & ~15); }\nstruct R48 { char z[48]; } __attribute__((aligned(16)));\n'
 for nn in ('u32 n = t->m_50; if (n > m) n = m;','u32 n = mn(t->m_50, m);','int n = t->m_50; if ((u32)n > m) n = m;','u32 n = mr(t->m_50, m);'):
  for q in ('fn_00bc8580(o, el(t, t->m_72), n * 48 & ~15);','cp(o, el(t, t->m_72), n * 48);','cp(o, el(t, t->m_72), n * sizeof(R48));'): O.append((h2,nn+' '+q))
A('00b60c30','Tm* t, void* o, u32 m','P2TmPvj',O,'void',500)
