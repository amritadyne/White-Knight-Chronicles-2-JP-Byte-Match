exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
H='''struct Op { int (*f)(struct Sq*); }; struct Cm { int m_0, m_4, m_8, m_12; int z[12]; }; struct Sq { char z[26]; s16 m_26; char z1[24]; int (**m_52)(Sq*); int (**m_56)(Sq*); char z2[26]; u16 m_86, m_88; }; extern "C" int fn_00a843c4(int, Cm*);
'''
O=[]
for a in ('m &= -(v != 0);','if (v == 0) m = 0;','m = v ? m : 0;'):
 for ty in ('int (*m_52)(Sq*)',):
  h=H.replace('int (**m_52)(Sq*); int (**m_56)(Sq*);','int (*m_52)(Sq*); int (*m_56)(Sq*);')
  for c1 in ('if (((s->m_88 >> a) & 1) && !m) return;','if ((s->m_88 >> a) & 1) { if (m == 0) return; }'):
   for d in ('Cm c;',):
    for tl in ('if (m) { c.m_0 = 5; c.m_4 = k | (b << 24); c.m_8 = k; c.m_12 = v * 32; } else { c.m_0 = 6; c.m_4 = k | (b << 24); c.m_8 = m; } fn_00a843c4(s->m_26, &c);','if (m == 0) { c.m_0 = 6; c.m_4 = k | (b << 24); c.m_8 = m; } else { c.m_0 = 5; c.m_4 = k | (b << 24); c.m_8 = k; c.m_12 = v * 32; } fn_00a843c4(s->m_26, &c);'):
     O.append((h,'int k = s->m_52(s); int v = s->m_52(s); int a = b; %s %s %s if ((s->m_86 >> b) & 1) { c.m_0 = 10; c.m_4 = a; fn_00a843c4(s->m_26, &c); } %s'%(a,c1,d,tl)))
G('00a9851c','void* z, Sq* s, int b, int m','PvP2Sqii',O,w=1500)
NB='''struct Nd { Nd* m_0; Nd* m_4; int m_8; }; struct Sn : Nd { char z[100]; void* m_112; }; struct Gc { u32 z[2]; int m_8; u32 z2[8]; char m_44[20]; int m_64, m_68; }; struct Q { char z[24]; const char* m_24; char z1[92]; char m_120[16]; };
extern "C" { %s; int fn_00a93740(Sn**); void fn_00a96130(void*); int fn_00a9614c(void*, Sn*, const char*); }
'''
O=[]
for g in ('extern Gc g_01538a80_','int xx_; } Gc g_01538a80_; extern "C" { extern int yy_'):
 for lp in ('for (int i = 0; i < n; ) { Sn* s = b[i++]; if (s->m_112) { int w = g_01538a80_.m_64; w += fn_00a9614c(q, s, p->m_24); g_01538a80_.m_64 = w; } }','for (int i = 0; i < n; i++) { Sn* s = b[i]; if (s->m_112) { int w = g_01538a80_.m_64; w += fn_00a9614c(q, s, p->m_24); g_01538a80_.m_64 = w; } }','for (int i = 0; i < n; i++) if (b[i]->m_112) g_01538a80_.m_64 += fn_00a9614c(q, b[i], p->m_24);'):
  for q in ('char* q = p->m_120;','void* q = (void*)((u32)p + 120);','#define q p->m_120\n'):
   for al in ('Sn** b = (Sn**)__builtin_alloca(g_01538a80_.m_8 * 4);','Sn* b[g_01538a80_.m_8];'):
    O.append((NB%g,'\n'+q+' fn_00a96130(q); if (p->m_24 && p->m_24[0]) { %s int n = fn_00a93740(b); %s }'%(al,lp)))
G('00a96398','Q* p','P1Q',O,w=1500)
sc,D=bat.score('00a96398',['#include "wkc2.h"\n'+h+'void f(Q* p) { %s }\n// as ._Z1fP1Q 00a96398\n'%b for h,b in O]); print(sc)
