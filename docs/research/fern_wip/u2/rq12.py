from rp1 import *
s=open(S+'/u2/last_00b3fde8.cpp').read(); H=s[:s.index('struct Jq {')].replace('fn_00bcdf90(void*, void*, u32, u32)','fn_00bcdf90(void*, u32, u32, u32)')
H+='''extern "C" { int fn_00bcdf90(void*, u32, u32, u32); void fn_00ae3564(void*, u32); void fn_00bcdf50(void*, u32); void fn_00bcdf70(void*, u32, u32); }
struct Cb { u32 b, e, c, x; }; struct Jq { R* r; u32 n; Cb c; u32 q; };
'''
H=H.replace('u32 x24, rc','u8 x24[3], id; u32 rc')
V=[]
for m1 in ('Cb c; u32 buf[32]; fn_00bcdf90(&c, (u32)buf, 128, 0); fn_00ae3564(&c, 0); u32 a = c.c - c.b; fn_00bcdf90(&c, (u32)buf, 128, 0); fn_00bcdf50(&c, 1); u32 b = c.c - c.b; if (a != 4) TR if (b != 4) TR if (a != b) TR','Cb c; u32 buf[32]; fn_00bcdf90(&c, (u32)buf, 128, 0); fn_00ae3564(&c, 0); int a = c.c - c.b; fn_00bcdf90(&c, (u32)buf, 128, 0); fn_00bcdf50(&c, 1); int b = c.c - c.b; if (a != 4) TR if (b != 4) TR if (a != b) TR'):
 for tl in ('u32 p = (u32)as(q->r, q->n, 50); fn_00bcdf90(&q->c, p, q->n, 0);','q->st();'):
  for sg in ('Jq* q','volatile Jq* q_c'):
   for e in ('q->q = q->c.c; fn_00bcdf70(&q->c, q->r->id, q->q);','u32 k = q->c.c; q->q = k; fn_00bcdf70(&q->c, q->r->id, k);'):
    V.append(H.replace('u32 q; };','u32 q; void st() { u32 p = (u32)as(r, n, 50); fn_00bcdf90(&c, p, n, 0); } };')+'#define TR __asm__ volatile ("tw 31,1,1");\nvoid f(%s, R* r, u32 n) { %s%s fn_00bcdf90(&q->c, 0, 0, 0); q->r = r; q->n = n; %s %s }\n// as ._Z1fP%s2JqP1Rj 00b40030\n'%(sg,'Jq* q = (Jq*)q_c; ' if '_c' in sg else '',m1,tl,e,'V' if 'vol' in sg else ''))
go('00b40030',V)
