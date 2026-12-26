import nr2; from nr2 import *
F.clear()
H=SA+'''struct R { u8 z[104]; u32 f0, sz; u32 f2; u16 n; u16 z2[5]; u64 d[256]; };
struct DL { u64 list[6]; u16 cnt, tot, num; u16 z3; R* t; u32 e; u16 c, g; };
struct L { u64 ea; u16 h8; u16 z1[7]; u32 w24; u16 h28, h30; u32 z2[4]; DL d; u8 z4[256-120]; };
extern "C" void* fn_00bc80a0(void*, int, unsigned long);
'''
KC=['if (i + k > n) { u32 m = n - i; k = 1; sz = 8; al = 16; if (m > 1) { m >>= 1; sz = m * 16; k = m * 2; al = sz; } } ','if (i + k > n) { u32 m = n - i; if (m > 1) { m >>= 1; sz = m * 16; k = m * 2; al = sz; } else { k = 1; sz = 8; al = 16; } } ','if (i + k > n) { u32 m = n - i; if (m <= 1) { k = 1; sz = 8; al = 16; } else { sz = (m >> 1) * 16; k = (m >> 1) * 2; al = sz; } } ']
SZ='u32 sz = k * 8; u32 al = (sz + 15) & ~15; '
SR=['while (c) { @ }','if (c) do { @ } while (c);']
G=['d->tot = tot; d->cnt = num;','d->cnt = num; d->tot = tot;']
for nc,b1,c_,e_,lp in itertools.product([NC[0].replace('t->n','n'),NC[1].replace('t->n','n')],(B1,B2),KC,[x.replace('N','n') for x in E_],SR[:1]):
 for tn in ('u32 n = t->n; ',):
  for rt,out in (('u32','l->w24 = 4096; l->h30 = RET;'),('u32','l->h30 = RET; l->w24 = 4096;')):
   fn='static inline u32 mk(DL* d, R* t, u32 x, u32 y, u32 e, u16 h, u16 g) { %s%s u32 c = cnt; u32 num = 0, tot = 0; u64* p = d->list; u32 i = y; u32 ea = (u32)&t->d[y]; %s d->t = t; d->e = e; d->num = cnt; d->c = g; d->g = h; d->cnt = num; d->tot = tot; return tot; }\n'%(tn,nc.replace('u32 n = n; ',''),lp.replace('@',b1+SZ+c_+D+e_.replace(' b;',' (u32)t->d;').replace(': b',': (u32)t->d')))
   s=H+fn+'void f(R* t, L* l, u32 x, u32 y, u32 e, u16 h, u16 g) { fn_00bc80a0(l, 0, 256); l->ea = t->f0; l->h8 = (t->sz + 15) >> 4; %s }'%out.replace('RET','mk(&l->d, t, x, y, e, h, g)')
   C('00b759a4','P1RP1Ljjjtt',s)
if __name__=='__main__': r=par('00b759a4',F['00b759a4'],120)
