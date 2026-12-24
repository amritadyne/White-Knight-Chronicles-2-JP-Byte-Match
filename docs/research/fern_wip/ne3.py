import sys,os,itertools
import ne1; from ne1 import *
F.clear()
from mam import main
HI=HH.replace('inline Bk()%s {%s} ','inline void init() { INIT } ').replace('NEW','al.n++; al.bytes += n;')
IN=['next = 0; prev = 0; w48 = 0; addr = 0; off = 0; size = 0; rc = 0; w16 = 0; w20 = 0; lo = 0; hi = 0; heap = 0; w44 = 0;','w48 = 0; next = 0; prev = 0; addr = 0; off = 0; size = 0; rc = 0; lo = 0; hi = 0; w16 = 0; w20 = 0; heap = 0; w44 = 0;','next = prev = 0; w48 = 0; addr = off = size = 0; rc = 0; lo = hi = 0; w16 = 0; w20 = 0; heap = 0; w44 = 0;','addr = 0; off = 0; size = 0; rc = 0; w16 = 0; w20 = 0; lo = 0; hi = 0; next = 0; prev = 0; heap = 0; w44 = 0; w48 = 0;']
BD2='u64 a = p->lo; u64 m = a % (u64)align; if (m) a += align - m; if (a <= p->hi && p->hi - a >= size) { END }'
EN='b->lo = a + size; b->hi = p->hi; p->hi = a; b->addr = a; b->next = p->next; if (b->next) b->next->prev = b; p->next = b; b->prev = p; fn_01058cc8(b->addr, &b->off); b->w16 = h->w4; b->size = size; h->n++; h->used += size; h->cnt[h->cat]++; h->sz[h->cat] += size; h->cur = b; b->heap = h; return b;'
P=[]
AL_='static inline Bk* nb() { al.n++; al.bytes += 52; return (Bk*)fn_00bcdf30(16, 52); }\n'
for ini in IN:
 for lp in ('for (int i = 0; i < 2; i++) { for (; p; p = p->next) { BODY } p = h->first; }','int i = 0; do { while (p) { BODY p = p->next; } p = h->first; i++; } while (i < 2);'):
  for hd in ('if (!h->first) return 0; Bk* b = nb(); if (!b) return 0; b->init();','if (h->first == 0) return 0; Bk* b = nb(); if (b == 0) return 0; size = (size + align - 1) & -align; b->init();'):
   for sg in ('size = (size + align - 1) & -align;','u32 z = (size + align - 1) & -align;'):
    t=(hd+(sg if '& -align' not in hd else '')+' Bk* p = h->cur; '+lp.replace('BODY',BD2.replace('END',EN))+' return 0;')
    if 'u32 z' in t: i=t.index('u32 z'); j=t.index(';',i); t=t[:j]+t[j:].replace('size;','z;').replace('>= size','>= z').replace('= size','= z').replace('+ size','+ z')
    P.append(SA+HI.replace('INIT',ini)+AL_+'Bk* f(Hp* h, u32 size, u32 align) { %s }'%t)
C('00b89d40','P2Hpjj',*dict.fromkeys(P))
P=[]
for ini in IN:
  for o in itertools.permutations(('b->lo = base;','b->hi = base + size;','h->w4 = x;','h->first = b;','h->cur = b;')):
   P.append(SA+HI.replace('INIT',ini)+AL_+'void f(Hp* h, u32 base, u32 size, u32 x) { Bk* b = nb(); b->init(); %s }'%' '.join(o))
C('00b89f90','P2Hpjjj',*P)
if __name__=='__main__': main()
