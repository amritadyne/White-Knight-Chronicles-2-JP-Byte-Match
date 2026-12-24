import sys,os,itertools
import nb7; from nb7 import *
F.clear()
from mam import main
HH='struct Bk; struct Hp { Bk* first; u32 w4, w8; Bk* cur; u32 z16, z20; u32 n; u32 used; u32 cat; u32 cnt[32]; u32 sz[32]; };\nstruct Al { u32 n, bytes; }; extern Al al __asm__("lbl_al");\nextern "C" { void* fn_00bcdf30(u32, u32); void fn_00bcdc40(void*); int fn_01058cc8(u32, u32*); }\nstruct Bk { u32 addr, off, size; int rc; u32 w16, w20, lo, hi; Bk* next; Bk* prev; Hp* heap; u32 w44, w48; inline Bk()%s {%s} void* operator new(__SIZE_TYPE__ n) { NEW return fn_00bcdf30(16, n); } void operator delete(void* p, __SIZE_TYPE__ n) { fn_00bcdc40(p); al.n--; al.bytes -= n; } };\n'
def H(init,body='',new='al.n++; al.bytes += n;'): return SA+(HH.replace('NEW',new)%(init,body))
P=[]
i0=' : '+', '.join(x+'(0)' for x in ('addr','off','size','rc','w16','w20','lo','hi','next','prev','heap','w44','w48'))
for dl in ('delete b;','fn_00bcdc40(b); al.n--; al.bytes -= 52;'):
 for o in itertools.permutations(('h->n--;','h->used -= b->size;','h->cnt[h->cat]--;','h->sz[h->cat] -= b->size;')):
  for l in ('b->prev->hi = b->hi; b->prev->next = b->next; if (b->next) b->next->prev = b->prev; h->cur = b->prev;','Bk* p = b->prev; p->hi = b->hi; p->next = b->next; if (p->next) p->next->prev = p; h->cur = p;'):
   if o.index('h->cnt[h->cat]--;')<o.index('h->sz[h->cat] -= b->size;') : P.append(H(i0)+'void f(Hp* h, Bk* b) { if (b) { %s %s %s } }'%(' '.join(o),l,dl))
C('00b89b98','P2HpP2Bk',*P)
P=[]
B0=['next = 0; prev = 0; w48 = 0; off = 0; size = 0; rc = 0; w16 = 0; w20 = 0; w44 = 0; addr = 0; heap = 0;','next = prev = 0; w48 = 0; off = 0; size = 0; rc = 0; w16 = 0; w20 = 0; w44 = 0; addr = 0; heap = 0;','w48 = 0; next = 0; prev = 0; addr = 0; off = 0; size = 0; rc = 0; lo = 0; hi = 0; w16 = 0; w20 = 0; heap = 0; w44 = 0;','addr = 0; off = 0; size = 0; rc = 0; w16 = 0; w20 = 0; lo = 0; hi = 0; next = 0; prev = 0; heap = 0; w44 = 0; w48 = 0;']
for ini,b in [(i0,'')]+[('',x) for x in B0]:
 for new in ('al.n++; al.bytes += n;','al.bytes += n; al.n++;'):
  for o in ('b->lo = base; b->hi = base + size; h->w4 = x; h->first = h->cur = b;','h->w4 = x; h->first = b; h->cur = b; b->lo = base; b->hi = base + size;','h->first = b; b->lo = base; b->hi = base + size; h->cur = b; h->w4 = x;','b->lo = base; b->hi = base + size; h->first = b; h->cur = b; h->w4 = x;','h->w4 = x; h->cur = b; h->first = b; b->lo = base; b->hi = base + size;'):
   P.append(H(ini,b,new)+'void f(Hp* h, u32 base, u32 size, u32 x) { Bk* b = new Bk; %s }'%o)
C('00b89f90','P2Hpjjj',*P)
if __name__=='__main__': main()
