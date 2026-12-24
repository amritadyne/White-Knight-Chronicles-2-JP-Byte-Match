import sys,os,itertools,re
import nf8; from nf8 import *
from nb7 import AS
F.clear()
from mam import main
def mm(s): return s
P=[];Q=[]
LG='fn_00c6b7a8(fn_00c61740(co, "MSG"));'
for al in ('u32 o = (cur + a - 1) & -a;','u32 o = (a + cur - 1) & -a;','u32 o = (cur + (a - 1)) & ~(a - 1);'):
 for st in ('cur = o + n; if (cur - p->first > p->size) { LG return 0; } return o;','cur = n + o; if (cur - p->first > p->size) { LG return 0; } return o;','u32 e = o + n; cur = e; if (e - p->first > p->size) { LG return 0; } return o;','Wb* q = p; cur = o + n; if (cur - q->first > q->size) { LG return 0; } return o;','cur = o + n; if (cur - p->first <= p->size) return o; LG return 0;'):
  for r in ('u32 o = c->al(n, a); if (!o) return -1; *out = o; return 0;','u32 o = c->al(n, a); int r = -1; if (o) { *out = o; r = 0; } return r;','u32 o = c->al(n, a); if (o) { *out = o; return 0; } return -1;','u32 o = c->al(n, a); if (o != 0) { r_ = o; return 0; } return -1;'):
   for (L_,pp) in ((P,'t->pa[t->ia]'),(Q,'t->pb[t->ib]')):
    for pr in ('Cb* c = X;','Cb& d = *X; Cb* c = &d;'):
     sg='u32& r_' if 'r_' in r else 'u32* out'
     s=SA+LX+'struct Wb { u32 first, z, size; }; struct Cb { Wb* p; u32 cur; inline u32 al(u32 n, u32 a) { %s %s } };\nstruct T { char z[448]; Cb* pa[2]; u32 ia; Cb* pb[2]; u32 ib; };\nint f(T* t, u32 n, u32 a, %s) { %s %s }'%(al,st.replace('LG',LG),sg,pr.replace('X',pp),r)
     L_.append((sg,s))
for a,L_ in (('00b7e050',P),('00b7df9c',Q)):
  C(a,'P1TjjPj',*[s for g,s in L_ if '*' in g]); C(a,'P1TjjRj',*[s for g,s in L_ if '&' in g])
P=[]
for ck in ('if (d->c->end - d->c->beg < s->c->cur - s->c->beg)','if (!(d->rem() >= s->use()))','if (d->rem() < s->use())'):
 for cp in ('fn_00bc8580((void*)d->c->beg, (void*)s->c->beg, s->use());','fn_00bc8580((void*)d->c->beg, (void*)s->c->beg, s->c->cur - s->c->beg);','cpy((void*)d->c->beg, (void*)s->c->beg, s->use());'):
  for sg in ('Ob* d, Ob* s','Ob* d, const Ob* s','Ob* d, Ob& s_'):
   for el in ('{ ASX; for (;;) {} }',):
    P.append((sg,SA+LX+AS+'extern "C" void* fn_00bc8580(void*, const void*, u32);\nstatic inline void cpy(void* a, const void* b, u32 n) { fn_00bc8580(a, b, n); }\nstruct Ct { u32 beg, end, cur; }; struct Ob { u32 z[5]; Ct* c; inline u32 rem() const { return c->end - c->beg; } inline u32 use() const { return c->cur - c->beg; } };\nvoid f(%s) { %s %s %s %s }'%(sg,'Ob* s = &s_;' if '&' in sg else '',ck,el.replace('ASX','ASS("m_EQ", "d:/project", 29)'),cp)))
C('00b76a1c','P2ObS0_',*[s for g,s in P if g=='Ob* d, Ob* s']);C('00b76a1c','P2ObPKS_',*[s for g,s in P if 'const' in g]);C('00b76a1c','P2ObRS_',*[s for g,s in P if '&' in g])
P=[]
OX=OO.replace('MK1','').replace('MK2','').replace('u32 z[19]; void* p76;','u32 z[20];').replace('struct O {','struct O { inline O() : w140(0), w148(0) {}')
for g0 in ('G.w20 = *h0;',):
 for lp in ('for (u32 i = 0; i < 8; i++) { o[i].init(w0, i); }','for (int i = 0; i < 8; i++) { o[i].init(w0, i); }'):
  for ini in itertools.permutations(('w140 = a;','w148 = i;','fn_00bc80a0(tab, 255, 28); n = 1;')):
   for df in ('fn_00bc8580(this, df, 80);','*(Df*)this = df0;'):
    for ob in ('n = 1; fn_00bc80a0(tab, 255, 32);','fn_00bc80a0(tab, 255, 32); n = 1;'):
     o2=OX.replace('inline void mark(u32 i) {  } };\nstruct H','inline void init(u32 a, u32 i) { %s %s } };\nstruct H'%(' '.join(ini),df))
     o2=o2.replace('struct H {','struct Df { u32 z[20]; }; extern const Df df0 __asm__("lbl_df"); struct Gz { u32 z[5]; u32 w20; }; extern Gz G __asm__("lbl_G"); extern u32 h0[] __asm__("lbl_h0");\nstruct H { inline H(u32 x);').replace('struct H { inline H(u32 x); u32 z;','struct H { inline H(u32 x); u32 w0;')
     o2=o2.replace('df, 80','&df0, 80')
     o2='extern "C" { void* fn_00bc8580(void*, const void*, u32); void* fn_00bc80a0(void*, int, u32); }\nstruct Df; extern const Df df0 __asm__("lbl_df");\n'+o2
     P.append(SA+o2+'inline H::H(u32 x) : w0(x) { %s %s %s }\ninline void* operator new(__SIZE_TYPE__, void* p) { return p; }\nvoid f(void* h, u32 x) { new (h) H(x); }'%(g0,lp,ob))
C('00b84464','Pvj',*P)
if __name__=='__main__': main()
