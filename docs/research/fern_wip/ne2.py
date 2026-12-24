import sys,os,itertools
import ne1; from ne1 import *
F.clear()
from mam import main
P=[]
for dl in ('delete b;',):
 for o in (0,1,2):
  oo=(('h->n--;','h->used -= b->size;','h->cnt[h->cat]--;','h->sz[h->cat] -= b->size;'),('h->used -= b->size;','h->n--;','h->sz[h->cat] -= b->size;','h->cnt[h->cat]--;'),('h->n--;','h->used -= b->size;','h->sz[h->cat] -= b->size;','h->cnt[h->cat]--;'))[o]
  for l in ('Bk* p = b->prev; Bk* n = b->next;','Bk* n = b->next; Bk* p = b->prev;'):
   for k in ('p->next = n; p->hi = b->hi;','p->hi = b->hi; p->next = n;'):
    for m in ('if (n) n->prev = p; h->cur = p;','h->cur = p; if (n) n->prev = p;','if (p->next) p->next->prev = p; h->cur = p;'):
     P.append(H(i0)+'void f(Hp* h, Bk* b) { if (b) { %s %s %s %s %s } }'%(' '.join(oo),l,k,m,dl))
     P.append(H(i0)+'void f(Hp* h, Bk* b) { if (b) { %s %s %s %s %s } }'%(l,' '.join(oo),k,m,dl))
     P.append(H(i0)+'void f(Hp* h, Bk* b) { if (b) { %s %s %s %s %s } }'%(l,k,m,' '.join(oo),dl))
C('00b89b98','P2HpP2Bk',*P)
P=[]
for ini,b in [('',B0[0]),(i0,'')]+[('',x) for x in B0]:
  for o in itertools.permutations(('b->lo = base;','b->hi = base + size;','h->w4 = x;','h->first = b;','h->cur = b;')):
   P.append(H(ini,b,'al.n++; al.bytes += n;')+'void f(Hp* h, u32 base, u32 size, u32 x) { Bk* b = new Bk; %s }'%' '.join(o))
C('00b89f90','P2Hpjjj',*P)
P=[]
BI=('w48 = 0; next = 0; prev = 0; addr = 0; off = 0; size = 0; rc = 0; lo = 0; hi = 0; w16 = 0; w20 = 0; heap = 0; w44 = 0;')
st=['b->off = 0;']
for i,(ini,b) in enumerate([(i0,''),('',BI)]):
 for A_ in ('(size + align - 1) & -align','(size + (align - 1)) & ~(align - 1)'):
  for lp in ('for (int i = 0; i < 2; i++) { for (; p; p = p->next) { BODY } p = h->first; }','int i = 0; do { while (p) { BODY p = p->next; } p = h->first; i++; } while (i < 2);'):
   for bd in ('u64 a = p->lo; u64 m = a % (u64)align; if (m) a += align - m; if (a <= p->hi && p->hi - a >= size) { END }','u64 a = p->lo; if (a % (u64)align) a += align - a % (u64)align; if (a <= (u64)p->hi && (u64)p->hi - a >= (u64)size) { END }'):
    for e in ('b->lo = a + size; b->hi = p->hi; p->hi = a; b->addr = a; b->next = p->next; if (b->next) b->next->prev = b; p->next = b; b->prev = p; fn_01058cc8(b->addr, &b->off); b->w16 = h->w4; b->size = size; h->n++; h->used += size; h->cnt[h->cat]++; h->sz[h->cat] += size; h->cur = b; b->heap = h; return b;',):
     P.append(H(ini,b)+'Bk* f(Hp* h, u32 size, u32 align) { if (!h->first) return 0; Bk* b = new Bk; size = %s; Bk* p = h->cur; %s return 0; }'%(A_,lp.replace('BODY',bd.replace('END',e))))
C('00b89d40','P2Hpjj',*P)
if __name__=='__main__': main()
