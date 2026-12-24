import sys,os,itertools,re
import nh2; from nh2 import *
F.clear()
from mam import main
P=[];Q=[]
for al in ('u32 o = (cur + a - 1) & -a;',):
 for st in ('Wb* q = p; u32 b = q->first; cur = o + n; if (cur - b > q->size) { LG return 0; } return o;','u32 b = p->first; cur = o + n; if (cur - b > p->size) { LG return 0; } return o;','u32 e = o + n; u32 b = p->first; cur = e; if (e - b > p->size) { LG return 0; } return o;','u32 b = p->first; u32 e = o + n; cur = e; if (e - b > p->size) { LG return 0; } return o;','u32 u = o + n - p->first; cur = o + n; if (u > p->size) { LG return 0; } return o;','if ((cur = o + n) - p->first > p->size) { LG return 0; } return o;','cur = o + n; if (us(p) > p->size) { LG return 0; } return o;'):
  for r in ('u32 o = c->al(n, a); if (!o) return -1; *out = o; return 0;','u32 o = c->al(n, a); if (o) { *out = o; return 0; } return -1;'):
   for (L_,pp) in ((P,'t->pa[t->ia]'),(Q,'t->pb[t->ib]')):
     L_.append(SA+LX+'struct Wb { u32 first, z, size; }; struct Cb { Wb* p; u32 cur; inline u32 us(Wb* q) { return cur - q->first; } inline u32 al(u32 n, u32 a) { %s %s } };\nstruct T { char z[448]; Cb* pa[2]; u32 ia; Cb* pb[2]; u32 ib; };\nint f(T* t, u32 n, u32 a, u32* out) { Cb* c = %s; %s }'%(al,st.replace('LG',LG),pp,r))
C('00b7e050','P1TjjPj',*P);C('00b7df9c','P1TjjPj',*Q)
P=[]
for ck in ('if (s->use() <= d->rem())','if (d->rem() >= s->use())','if (s->c->cur - s->c->beg <= d->c->end - d->c->beg)','u32 us = s->use(); u32 b = s->c->beg; if (us <= d->rem())','Ct* q = s->c; Ct* p = d->c; if (q->cur - q->beg <= p->end - p->beg)','Ct* q = s->c; Ct* p = d->c; if (p->end - p->beg >= q->cur - q->beg)'):
 for cp in ('fn_00bc8580((void*)d->c->beg, (void*)s->c->beg, s->use());','cpy((void*)d->c->beg, (void*)s->c->beg, s->use());','cpy((void*)d->c->beg, (void*)s->c->beg, s->c->cur - s->c->beg);'):
  for fm in (0,1,2):
    if 'us =' in ck: cp=cp.replace('s->use()','us')
    A='ASS("m_EQ", "d:/project", 29); for (;;) {}'
    b={0:'%s { %s return; } %s'%(ck,cp,A),1:'%s { %s } else { %s }'%(ck,cp,A),2:'%s { } else { %s } %s'%(ck,A,cp)}[fm]
    P.append(SA+LX+AS+'extern "C" void* fn_00bc8580(void*, const void*, u32);\nstatic inline void cpy(void* a, const void* b, u32 n) { fn_00bc8580(a, b, n); }\nstruct Ct { u32 beg, end, cur; }; struct Ob { u32 z[5]; Ct* c; inline u32 rem() const { return c->end - c->beg; } inline u32 use() const { return c->cur - c->beg; } };\nvoid f(Ob* d, Ob* s) { %s }'%b)
C('00b76a1c','P2ObS0_',*P); C('00b76a1c','P2ObRS_',*[p.replace('Ob* d, Ob* s)','Ob* d, Ob& s)').replace('s->','s.') for p in P])
if __name__=='__main__': main()
