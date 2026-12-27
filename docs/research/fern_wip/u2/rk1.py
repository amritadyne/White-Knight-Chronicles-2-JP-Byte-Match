from rf1 import *
CL='"r0", %s"r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"'
def sc(name,n,ret='int'):
    regs=['r%d'%i for i in range(3+n,8)]
    return 'static inline %s %s(%s, int k) { %s register u64 n __asm__("11") = k; __asm__ volatile ("sc" : %s, "+r"(n) : : %s); return p1; }\n'%(ret,name,', '.join('u64 a%d'%(i+1) for i in range(n)),' '.join('register u64 p%d __asm__("%d") = a%d;'%(i+1,3+i,i+1) for i in range(n)),', '.join('"+r"(p%d)'%(i+1) for i in range(n)),CL%''.join('"%s", '%r for r in regs))
rcv='''struct Ev { u64 s, d1, d2, d3; };
static inline int rcv(u32 q, Ev* e, u64 to) { register u64 p1 __asm__("3") = q; register u64 p2 __asm__("4") = (u32)e; register u64 p3 __asm__("5") = to; register u64 n __asm__("11") = 130; register u64 p4 __asm__("6"); register u64 p5 __asm__("7"); __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(p3), "=r"(p4), "=r"(p5), "+r"(n) : : "r0", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); e->s = p2; e->d1 = p3; e->d2 = p4; e->d3 = p5; return p1; }
'''
V=[]
h='#include "wkc2.h"\nextern "C" { int fn_00bcc1d0(const char*, ...); int fn_00bcdd50(u32, u32); int fn_00bcdc80(const char*); void fn_0105b1a8(u64)NR; }\n'
for nr in ('',' throw()'):
 for q in ('u32','int'):
  for lp in ('for (;;) { Ev e; rcv(a->q, &e, 0); if (e.s == 0xfee1deadULL) { E0 } BD }','Ev e; for (;;) { rcv(a->q, &e, 0); if (e.s == 0xfee1deadULL) { E0 } BD }','Ev e; while (1) { rcv(a->q, &e, 0); if (e.s != 0xfee1deadULL) { BD } else { E0 } }'):
   for bd in ('u32 t = e.d1; int r = fn_00bcdd50(t, (u32)e.d3); r = sc2(t, (u32)r, 190); if (r) { fn_00bcc1d0("sys_spu_thread_write_spu_mb failed (%d)\\n", r); fn_0105b1a8(-1); }','u32 t = (u32)e.d1; u32 x = (u32)e.d3; u32 r = fn_00bcdd50(t, x); int z = sc2(t, r, 190); if (z != 0) { fn_00bcc1d0("sys_spu_thread_write_spu_mb failed (%d)\\n", z); fn_0105b1a8(-1); }'):
    V.append(h.replace('NR',nr)+rcv+sc('sc2',2)+'struct A { u32 s; %s q; };\nvoid f(A* a) { '%q+lp.replace('E0','fn_00bcdc80("Finalizing the spu printf handler"); fn_0105b1a8(0);').replace('BD',bd)+' }\n// as ._Z1fP1A 00b310d4\n')
try2('00b310d4',V,1500)
V=[]
h='''#include "wkc2.h"
extern "C" { int fn_00bcc1d0(const char*, ...); int fn_0105afe8(void*, void*); int fn_0105b1e8(void*, void*, void*); }
struct MA { u32 p, r; char nm[8]; }; struct CA { char nm[8]; }; struct SA { u32 p, s; u64 k; int fl; u32 pad; char nm[8]; };
struct Mx { u64 x[3]; }; struct Cv { u32 x[2]; };
'''
for a in ('Q* q','Q'):
 for at in ('MA m; m.p = 2; m.r = 32; m.nm[0] = 0;','MA m; m.r = 32; m.p = 2; m.nm[0] = 0;'):
  for ca in ('CA c1; c1.nm[0] = 0; CA c2; c2.nm[0] = 0; fn_0105b1e8(&q->c1, &q->m2, &c1); fn_0105b1e8(&q->c2, &q->m2, &c2);','CA c1, c2; c2.nm[0] = 0; c1.nm[0] = 0; fn_0105b1e8(&q->c1, &q->m2, &c1); fn_0105b1e8(&q->c2, &q->m2, &c2);'):
   for sa in ('SA s; s.p = 2; s.s = 512; s.k = 0; s.fl = 0; s.nm[0] = 0;','SA s; s.p = 2; s.s = 512; s.nm[0] = 0; s.k = 0; s.fl = 0;'):
    for i in ('q->n = n - 1; q->rd = 0; q->cnt = 0;','q->cnt = 0; q->rd = 0; q->n = n - 1;'):
     for un in ('int','u32'):
      V.append(h+sc('sc4',4)+'struct Q { u32 z[6]; int n; int rd; Mx m1, m2; Cv c1, c2; int cnt; u32 sem; };\nvoid f(Q* q, %s n) { '%un+i+at+' int r = fn_0105afe8(&q->m1, &m); if (r) fn_00bcc1d0("sys_lwmutex_create failed: %d\\n", r); fn_0105afe8(&q->m2, &m); '+ca+' '+sa+' sc4((u32)&q->sem, (u32)&s, 0, (int)(n - 1), 90); }\n// as ._Z1fP1Q%s 00b32aec\n'%{'int':'i','u32':'j'}[un])
V=V[:len(V)//2]
try2('00b32aec',V,1500)
