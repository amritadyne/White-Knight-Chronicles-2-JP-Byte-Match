import os,re,itertools,random
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
h='''#include "wkc2.h"
struct Cu { u32 z[2]; u32* m_8; }; struct Cx { char z[592]; u32 a[16]; u32 c[16]; char y[11216]; u32 m_11936; };
struct Cy { char z[592]; int a[16]; int c[16]; char y[11216]; u32 m_11936; };
static inline void pv(Cu* k, u32 r, u32 v) { u32* p = k->m_8; p[0] = r | 0x40000; p[1] = v; k->m_8 = p + 2; }
static inline void px(Cu* k, u32 r, u32 v) { u32* p = k->m_8; p[0] = r | 0x40000; p[1] = v; k->m_8 += 2; }
static inline u32 ga(const CX* t, u32 i) { return t->a[i]; }
static inline u32 gb(u32 i, const CX* t) { return t->a[i]; }
static inline u32* gc(u32 i, CX* t) { return (u32*)&t->c[i]; }
'''
V=[]
for cx in ('Cx','Cy'):
 for ity in ('u32','int'):
  for a in ('t->a[i]','ga(t, i)','gb(i, t)'):
   for b in ('u32 b = m & 1; m >>= 1; ','bool b = m & 1; m >>= 1; ','bool b = (m & 1) != 0; m >>= 1; ','u8 b = m & 1; m >>= 1; ','int b = m & 1; m >>= 1; ',''):
    for cc in ('if (A && b) continue; if (t->c[i]) continue; XX','if (!A || !b) { if (!t->c[i]) { XX } }','if (!A || !b) { u32* c = gc(i, t); if (!*c) { XX } }','if (A == 0 || b == 0) if (t->c[i] == 0) { XX }'):
     for px in ('pv','px'):
      x='t->c[i] = 1; %s(k, 5952 + i * 4, 2); %s(k, 5760 + i * 4, 0);'%(px,px)
      if '*c' in cc: x=x.replace('t->c[i] = 1','*c = 1')
      c2=cc.replace('A',a).replace('XX',x)
      if not b: c2=c2.replace('!b','!(m & 1)').replace('&& b','&& (m & 1)').replace('b == 0','(m & 1) == 0')
      lp='for (%s i = 0; i < 16; i++) { %s%s }'%(ity,b,c2) if b else 'for (%s i = 0; i < 16; i++, m >>= 1) { %s }'%(ity,c2)
      V.append(h.replace('CX',cx)+'void f(%s* t, Cu* k) { u32 m = t->m_11936; %s }\n// as ._Z1fP2%sP2Cu 00b41084\n'%(cx,lp,cx))
go('00b41084',V)
hb=open(S+'/tym/p20_00b3290c.cpp').read(); i=hb.index('p->m_0 = (u32)'); H=hb[:i]
A={0:'p->m_0 = (u32)lbl_01333580;',8:'p->m_8 = ((u32)lbl_0000d510 + 15) >> 4;',48:'p->m_48 = (64ull << 32) | b;',10:'p->m_10 = 16;',56:'p->m_56 = (15232ull << 32) | a;',28:'p->m_28 = 2816;',16:'p->m_16 = 1;',20:'p->m_20 = 128;',36:'p->m_36 = 0;',12:'p->m_12 = 0;',30:'p->m_30 = 0;'}
V=[]; random.seed(3)
base=[0,8,10,48,56,30,16,20,36,28,12]
for z in range(700):
  o=base[:]
  for q in range(random.randint(0,3)):
    x=o.pop(random.randrange(11)); o.insert(random.randrange(11),x)
  V.append(H.replace('const char* m_24','u32 m_24')+' '.join(A[k] for k in o)+' }\n// as ._Z1fP2Jbjj 00b3290c\n')
go('00b3290c',V)
