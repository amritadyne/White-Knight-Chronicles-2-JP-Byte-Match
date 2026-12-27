exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
SW=['switch (v) { case 2: return 2; case 3: return 3; case 4: return 4; case 5: return 5; } return 1;','switch (v) { case 2: return 2; case 3: return 3; case 4: return 4; case 5: return 5; default: return 1; }','u32 r; switch (v) { case 2: r = 2; break; case 3: r = 3; break; case 4: r = 4; break; case 5: r = 5; break; default: r = 1; } return r;']
for sw in SW:
 for ty in ('u32','int'):
  for vo in ('','volatile '):
   h='struct Tx { char z[36]; %su32 m_36, m_40, m_44; char y[8]; u32 m_56, m_60, m_64; };\nstatic inline u32 mp(%s v) { %s }\n'%(vo,ty,sw)
   for st in ('t->m_36 = a; t->m_40 = b; t->m_44 = c;',):
    O.append((h,st+' t->m_56 = mp(t->m_36); t->m_60 = mp(t->m_40); t->m_64 = mp(t->m_44);'))
    O.append((h.replace('m_36, m_40, m_44','m_36[3]').replace('m_56, m_60, m_64','m_56[3]'),'t->m_36[0] = a; t->m_36[1] = b; t->m_36[2] = c; for (int i = 0; i < 3; i++) t->m_56[i] = mp(t->m_36[i]);'))
A('00b48040','Tx* t, u32 a, u32 b, u32 c','P2Txjjj',O,'void',500)
O=[]
for mi in ('u32','int'):
 h='''struct De { int m_0, m_4; u32 m_8; u8 m_12; u32 m_16, m_20; u16 m_24, m_26; u8 m_28, m_29; u16 m_30, m_32; };
struct Sf { u32 m_0, m_4, m_8, m_12; %s m_16, m_20; int m_24; u32 m_28, m_32; u8 m_36, m_37; };
extern "C" int fn_00b7ff60(De*, u32);
static inline u8 k1(int v) { switch (v) { case 1: return 3; case 2: return 4; case 0: return 0; } return 5; }
static inline int k2(int v) { switch (v) { case 2: return 5; case 4: return 2; case 1: return 4; } return 1; }
static inline u8 l1(int v) { if (v == 1) return 3; if (v == 2) return 4; if (v == 0) return 0; return 5; }
static inline int l2(int v) { if (v == 2) return 5; if (v == 4) return 2; if (v == 1) return 4; return 1; }
'''%mi
 for a,b in (('k1','k2'),('l1','l2')):
  for tl in ('if (d.m_4 == 1 || d.m_4 == 2) s->m_24 = d.m_4;','switch (d.m_4) { case 1: case 2: s->m_24 = d.m_4; }','if (d.m_4 == 1) s->m_24 = 1; else if (d.m_4 == 2) s->m_24 = 2;','switch (d.m_4) { case 1: s->m_24 = 1; break; case 2: s->m_24 = 2; break; }'):
   for o in ('d.m_29 = s->m_36; d.m_28 = s->m_37; d.m_16 = s->m_28; d.m_20 = s->m_32;','d.m_16 = s->m_28; d.m_20 = s->m_32; d.m_28 = s->m_37; d.m_29 = s->m_36;'):
    O.append((h,'De d; %s d.m_12 = %s(s->m_16); d.m_0 = %s(s->m_20); d.m_24 = s->m_8; d.m_26 = s->m_12; fn_00b7ff60(&d, 0); s->m_0 = d.m_30; s->m_4 = d.m_32; %s'%(o,a,b,tl)))
    O.append((h,'De d; d.m_0 = %s(s->m_20); %s d.m_12 = %s(s->m_16); d.m_24 = s->m_8; d.m_26 = s->m_12; fn_00b7ff60(&d, 0); s->m_0 = d.m_30; s->m_4 = d.m_32; %s'%(b,o,a,tl)))
A('00b47e14','Sf* s','P2Sf',O,'void',700)
O=[]
h='struct Pz { u16 m_0, m_2, m_4, m_6; }; struct Xz { u32 z[2]; u32 m_8; }; struct Qz { u16 m_0, m_2, m_4; u8 m_6, m_7; u32 m_8; }; extern "C" { RR fn_00b895b0(u32); u32 fn_00b89588(u32); extern const u8 g_011be3a0_[]; }\n'
for r in ('u8','u32','int'):
 for o in itertools.permutations(('q->m_2 = 0;','q->m_6 = g_011be3a0_[p->m_2];','q->m_8 = z + p->m_6;')):
  O.append((h.replace('RR',r),'q->m_7 = fn_00b895b0(x->m_8); u32 z = fn_00b89588(x->m_8); '+' '.join(o)))
  O.append((h.replace('RR',r),'q->m_7 = fn_00b895b0(x->m_8); '+' '.join(o).replace('z +','fn_00b89588(x->m_8) +')))
A('00b49c4c','Pz* p, Xz* x, Qz* q','P2PzP2XzP2Qz',O,'void',500)
O=[]
h='extern "C" int fn_00b78d00(void*, u16*, u16*, u16*, u16*, float*, float*, float*, float*); struct Hh { u32 m_0; void* m_4; };\n'
for dc in ('u16 z, x, y, w; float n, m; float v[4];','u16 z; u16 x; u16 y; u16 w; float n; float m; float v[4];','float v[4]; float m, n; u16 w, y, x, z;'):
 for o in ('*a = x; *b = y; *c = z; *d = w; *e = n; *g = m;','*c = z; *a = x; *b = y; *d = w; *e = n; *g = m;'):
  O.append((h,dc+' fn_00b78d00(h->m_4, &x, &y, &z, &w, &n, &m, v, v); '+o))
A('00b55a8c','Hh* h, u32* a, u32* b, u32* c, u32* d, float* e, float* g','P2HhPjS1_S1_S1_PfS2_',O,'void',600)
O=[]
h='struct Tm { char z[16]; u32 m_16; char y[30]; u16 m_50; char x[12]; u32 m_64; u32 m_68; u32 m_72; };\n'
for lp in ('for (u16 i = 0; i < n; i++) if (p[i] == id) return i; return n;','for (int i = 0; i < n; i = (u16)(i + 1)) if (p[i] == id) return i; return n;'):
 for pp in ('u32* p = (u32*)((char*)t + t->m_64 + t->m_16);','u32* p = (u32*)(t->m_16 + ((char*)t + t->m_64));'):
  for nn in ('u16','int','u32'): O.append((h,'%s n = t->m_50; %s %s'%(nn,pp,lp)))
A('00b60a50','Tm* t, u32 id','P2Tmj',O,'int',500)
O=[]
h+='extern "C" void fn_00bc8580(void*, const void*, u32);\n'
for nn in ('u32 n = t->m_50; if (n > m) n = m;','u32 n = t->m_50 > m ? m : t->m_50;','u32 n = m < t->m_50 ? m : t->m_50;','u32 n = t->m_50; n = n > m ? m : n;'):
 for pp in ('(char*)t + t->m_72 + t->m_16','t->m_16 + ((char*)t + t->m_72)'):
  for q in ('n * 48','n * 48 & ~15','(n * 48 / 16) * 16'): O.append((h,'%s fn_00bc8580(o, %s, %s);'%(nn,pp,q)))
A('00b60c30','Tm* t, void* o, u32 m','P2TmPvj',O,'void',500)
