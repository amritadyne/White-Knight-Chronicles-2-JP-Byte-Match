from rp1 import *
import itertools,sys
s=open('/home/user/land/src/game/o3_00b3fa38.cpp').read().replace('_00b3fa38','')
H=s[:s.index('struct Jq {')].replace('x4, e, w, x16;','x4, e, w; int x16;')+'extern "C" void fn_00bc8580(void*, const void*, u32);\n'
US='static inline void us(int t) { register u64 r3 __asm__("3") = (u32)t; register u32 r11 __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); }'
CM=['static inline void cm(R* r, u32 n) { if (!(r->busy && r->sz >= n)) TR; r->w += n; if (r->e == r->w) r->w = r->b; r->sz = 0; r->busy = 0; }',
'static inline void cm(R* r, u32 n) { if (r->busy == 0 || r->sz < n) TR; u32 w = r->w + n; r->w = w; if (r->e == w) r->w = r->b; r->sz = 0; r->busy = 0; }',
'static inline void cm(R* r, u32 n) { if (r->busy && r->sz >= n) ; else TR; r->w = n + r->w; if (r->e == r->w) r->w = r->b; r->sz = 0; r->busy = 0; }']
CM=[c.replace('TR','__asm__ volatile ("tw 31,1,1")') for c in CM]
CM=[c.replace('r->sz = 0; r->busy = 0;','r->busy = 0; r->sz = 0;') for c in CM]+[c.replace('r->sz = 0; r->busy = 0;','r->sz = r->busy = 0;') for c in CM]
AL=lambda k:'(n + %d) & ~127u'%k
V={'00b3f87c':[], '00b3fbc8':[], '00b3fde8':[]}
import re
for u in (0,1):
 h0=H if u==0 else re.sub(r'static inline int us\(.*\n',lambda m:US+'\n',H)
 for c in CM:
  for g in ('struct Jq { R* r; u32 p; void* get(u32 n) { void* q = as(r, n, 50); cm(r, n); p = (u32)q; return q; } };','struct Jq { R* r; u32 p; void* get(u32 n) { p = (u32)as(r, n, 50); cm(r, n); return (void*)p; } };','struct Jq { R* r; u32 p; void* get(u32 n) { void* q = as(r, n, 50); p = (u32)q; cm(r, n); return q; } };'):
   h=h0+c+'\n'+g+'\n'
   V['00b3f87c'].append(h+'void* f(Jq* q, u32 n) { return q->get(%s); }\n// as ._Z1fP2Jqj 00b3f87c\n'%AL(127))
   h+='struct Ow { u32 z[3]; Jq* q; }; '
   for t in ('R* r = o->q->r; return (void*)((u32)p - r->b + r->x4);','return (void*)((u32)p - o->q->r->b + o->q->r->x4);','R* r = o->q->r; u32 k = (u32)p - r->b; return (void*)(k + r->x4);'):
     V['00b3fbc8'].append(h+'void* f(Ow* o, void* s, u32 n) { void* p = o->q->get(%s); fn_00bc8580(p, s, n); %s }\n// as ._Z1fP2OwPvj 00b3fbc8\n'%(AL(639),t))
   for t in ('R* r = o->q->r; u32 k = (u32)p - r->b + r->x4; if (r->x16 == 1) k |= 0x80000000; return (void*)k;','R* r = o->q->r; return (void*)((u32)p - r->b + r->x4 | (r->x16 == 1 ? 0x80000000 : 0));'):
     V['00b3fde8'].append(h+'void* f(Ow* o, void* s, u32 n) { void* p = o->q->get(%s); fn_00bc8580(p, s, n); %s }\n// as ._Z1fP2OwPvj 00b3fde8\n'%(AL(127),t))
for a in sys.argv[1:] or V: go(a,V[a])
