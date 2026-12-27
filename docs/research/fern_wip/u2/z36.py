exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/z30.py').read(); exec(t[t.index("LN='''"):t.index("SN='struct")])
PT='struct Hn : Ln { int m_8, m_12; }; struct Po : Ln { int m_8, m_12, m_16, m_20; Hn m_24, m_40; char m_56[96]; int m_152, m_156, m_160, m_164; s64 m_168; float m_176, m_180, m_184; }; struct Gp { char z[4]; Ln m_4; char z1[12]; Po* m_24; char z2[64]; char m_92[96]; }; %s; extern "C" { void fn_00bc8580(void*, const void*, u32); }\nstatic inline void ih(Hn* h) { h->m_12 = 0; h->m_8 = -1; h->n = h->p = h; }\nstatic inline void ih2(Hn* h) { h->p = h->n = h; h->m_8 = -1; h->m_12 = 0; }\n'
e=EE('sgxport.c',608,'empty port slot\\n').replace('g_0141b690_[0] & 1','g_0141b690_[0] & 2').replace('1 & g_0141b690_[0]','2 & g_0141b690_[0]')
print(e[:120])
DLx=DL
O=[]
for gx in ('extern "C" { extern Gp g_01534c14_; }','Gp g_01534c14_ = {{1}}'):
 for ad in AD:
  for ini in ('ih(&p->m_24); ih(&p->m_40); ','ih2(&p->m_24); ih2(&p->m_40); ','ih2(&p->m_40); ih2(&p->m_24); '):
   for z in ('p->m_160 = 0; p->m_164 = -1; p->m_168 = 0; p->m_184 = 0; p->m_176 = 0; p->m_180 = 0;',):
    for ty in ('float','int'):
     for un in ('rm(p);',):
      for k in ('p->m_16 = b; p->m_20 = a; p->m_12 = 1;','p->m_12 = 1; p->m_16 = b; p->m_20 = a;'):
       H=(DL+LN+ad+PT%gx).replace('float m_176, m_180, m_184','%s m_176, m_180, m_184'%ty)
       O.append((H.replace('g_0143156c_','g_01431570_') if 0 else H,'Po* p = g_01534c14_.m_24; if (p->m_8 < 0) { %s return -1; } '%e.replace('g_0143156c_','g_01431570_')+ini+k+' if (a == 1) fn_00bc8580(p->m_56, g_01534c14_.m_92, 96); '+z+' '+un+' ad(&g_01534c14_.m_4, p); return p->m_8;'))
G('00a86f7c','int a, int b','ii',O,'int',w=1200)
sc,D=bat.score('00a86f7c',['#include "wkc2.h"\n'+h+'int f(int a, int b) { %s }\n// as ._Z1fii 00a86f7c\n'%b for h,b in O]); print(sc)
H='struct Ns; struct Rg { int k, a, b; }; struct Vv { char z[17]; s8 m_17; char z1[72]; s16 m_90, z2, m_94; int m_96; char z3[152]; %s m_252[8]; s16 m_348, z4, m_352; }; extern "C" { int g_xx_; }\n'
O=[]
for rg in ('Rg','Rx'):
 for u in ('s16','u16'):
  for c in ('if (k != 3) { if (v->m_17 > 2) { a += 637; b += 637; } else { a += 256; b += 256; } }','if (k != 3) { int o = v->m_17 > 2 ? 637 : 256; a += o; b += o; }','int o = 0; if (k != 3) { if (v->m_17 > 2) o = 637; else o = 256; a += o; b += o; }'):
   for cl in ('if (a < 0) a = 0; if (b < 0) b = 0; if (v->m_96 > 0) { int l = v->m_96 / v->m_90 * v->m_94; if (a > l) a = l; if (b > l) b = l; }',):
    for t_ in ('if (a >= b) return 0; int i = v->m_348; v->m_352++; v->m_348 = i + 1; Rg* r = (Rg*)&v->m_252[i]; r->b = b; r->k = k; r->a = a; return 1;','if (a < b) { Rg* r = (Rg*)&v->m_252[v->m_348]; r->k = k; r->a = a; r->b = b; v->m_348++; v->m_352++; return 1; } return 0;','if (a < b) { Rg* r = (Rg*)&v->m_252[v->m_348++]; r->k = k; r->a = a; r->b = b; v->m_352++; return 1; } return 0;','if (a < b) { Rg* r = (Rg*)&v->m_252[v->m_348++]; v->m_352++; r->k = k; r->a = a; r->b = b; return 1; } return 0;'):
     O.append((H.replace('%s m_252','Rg m_252').replace('int k, a, b','int k, a, b')+('' if rg=='Rg' else ''),c+' '+cl+' '+t_))
G('00a8833c','Vv* v, int k, int a, int b','P2Vviii',O[:24],'int',w=1200)
H='''struct Sq; struct Fl { char z[8]; u16 m_8, m_10; int m_12; u32 m_16; u8 m_20[4]; }; struct Vo { char z[20]; Fl* m_20; s16 m_24; char z1[4]; s16 m_30, m_32; char z2[30]; u8* m_64; u32 m_68; u8* m_72; }; struct Ev { int z, m_4, m_8, m_12, m_16; };
extern "C" { void fn_00a98008(Sq*, int); int fn_00a94c78(int); Fl* fn_00a95188(int, int, int); Vo* fn_00a98a38(Sq*, int, int, int, int); void fn_00a94c20(int); }
static inline u16 b2(u16 v) { return (v >> 8) | (v << 8); } static inline u32 b4(u32 v) { return (v << 24) | ((v << 8) & 0xff0000) | (v >> 24) | ((v >> 8) & 0xff00); } static inline u32 b5(u32 v) { return (v << 24) | ((v >> 24) & 0xff) | ((v << 8) & 0xff0000) | ((v >> 8) & 0xff00); }
'''
O=[]
for b4 in ('b4','b5'):
 for sg in ('u16','s16'):
  for st in ('v->m_20 = f; v->m_24 = b; v->m_30 = k; v->m_32 = n; v->m_68 = SW; v->m_72 = f->m_20; v->m_64 = f->m_20;','v->m_20 = f; v->m_64 = v->m_72 = f->m_20; v->m_68 = SW; v->m_24 = b; v->m_30 = k; v->m_32 = n;','v->m_20 = f; v->m_68 = SW; v->m_24 = b; v->m_30 = k; v->m_32 = n; v->m_72 = v->m_64 = f->m_20;'):
   for fl in ('Fl* f = fn_00a95188(b, k, n); if (f) { Vo* v = fn_00a98a38(s, a, 0, X8, X10); if (v) { ST return; } } if (b >= 0) fn_00a94c20(b);',):
    O.append((H.replace('inline u16 b2','inline %s b2'%sg),'int a = e->m_4, b = e->m_8, k = e->m_12, n = e->m_16; fn_00a98008(s, a); if (!fn_00a94c78(b)) return; '+fl.replace('X8','(s16)b2(f->m_8)').replace('X10','(s16)b2(f->m_10)').replace('ST',st.replace('SW',b4+'(f->m_16)'))))
G('00a9a128','Sq* s, const Ev* e','P2SqPK2Ev',O,w=1200)
