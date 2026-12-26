import re,itertools; from ng5 import *
from par import par
import sweep
F.clear()
H=SA+'''struct R { u8 z[104]; u32 f0, sz; u32 f2; u16 n; u16 z2[5]; u64 d[256]; };
struct L { u16 z0[4]; u16 h8; u16 z1[7]; u32 w24; u16 h28, h30; u32 z2[4]; u64 list[6]; u16 cnt, tot, num; u16 z3; R* t; u32 e; u16 c, g; u8 z4[256-116]; };
extern "C" void* fn_00bc80a0(void*, int, unsigned long);
'''
NC=['u32 cnt = x > y ? x - y : t->n + x - y;','u32 cnt; if (x > y) cnt = x - y; else cnt = t->n + x - y;','u32 n = t->n; u32 cnt = x > y ? x - y : n + x - y;']
B1='u32 k = c <= 1 ? 1 : c & ~1; if (ea & 15) k = 1; '
B2='u32 k = 1; if (c > 1) k = c & ~1; if (ea & 15) k = 1; '
C_='u32 sz = k * 8; u32 al = (sz + 15) & ~15; if (i + k > N) { u32 m = N - i; if (m <= 1) { k = 1; sz = 8; al = 16; } else { k = m >> 1 << 1; sz = (m >> 1) * 16; al = sz; } } '
C2='u32 sz = k * 8; u32 al = (sz + 15) & ~15; if (i + k > N) { u32 m = N - i; k = 1; sz = 8; al = 16; if (m > 1) { m >>= 1; sz = m * 16; k = m * 2; al = sz; } } '
C3='if (i + k > N) { k = N - i; if (k > 1) k = k & ~1; else k = 1; } u32 sz = k * 8; u32 al = (sz + 15) & ~15; '
D='*p++ = ((u64)sz << 32) | ea; c -= k; tot += al; num++; '
E_=['u32 j = i + k; ea = N > j ? ea + sz : b; i = j % N; ','if (N > i + k) ea += sz; else ea = b; i = (i + k) % N; ']
P=[]
for nc,b1,c_,e_ in itertools.product(NC,(B1,B2),(C_,C2,C3),E_):
 for lp in ('while (c != 0) { @ }',):
  for ty in ('u32','u64'):
   s=H+'void f(R* t, L* l, u32 x, u32 y, u32 e, u16 h, u16 g) { fn_00bc80a0(l, 0, 256); l->h8 = (t->sz + 15) >> 4; %s u32 c = cnt; u32 num = 0, tot = 0; u64* p = l->list; u32 i = y; u32 ea = (u32)&t->d[y]; u32 b = (u32)t->d; %s l->h30 = tot; l->w24 = 4096; l->cnt = num; l->tot = tot; l->num = cnt; l->t = t; l->e = e; l->c = g; l->g = h; }'%(nc,lp.replace('@',b1+c_+D+e_))
   s=s.replace('N >','%s >'%('n' if 'u32 n' in nc else 't->n')).replace('> N','> '+('n' if 'u32 n' in nc else 't->n')).replace('N - i','%s - i'%('n' if 'u32 n' in nc else 't->n')).replace('% N','% '+('n' if 'u32 n' in nc else 't->n'))
   if ty=='u64': continue
   C('00b759a4','P1RP1Ljjjtt',s)
if __name__=='__main__': r=par('00b759a4',F['00b759a4'],120)
