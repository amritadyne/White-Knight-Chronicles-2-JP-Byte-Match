import nr3; from nr3 import *
HB=nr3.H
F.clear()
KC=['if (i + k > n) { u32 m = n - i; k = m > 1 ? (m >> 1) * 2 : 1; } ','if (i + k > n) { u32 m = n - i; k = 1; if (m > 1) k = m / 2 * 2; } ','if (i + k > n) { u32 m = n - i; if (m <= 1) k = 1; else k = (m >> 1) << 1; } ','if (i + k > n) { k = n - i; if (k <= 1) k = 1; else k = (k >> 1) << 1; } ']
KF='static inline u32 kk(u32 c) { return c > 1 ? c / 2 * 2 : 1; }\n'
KC.append('if (i + k > n) k = kk(n - i); ')
BB=[B1,B2,'u32 k = kk(c); if (ea & 15) k = 1; ','u32 k = (ea & 15) ? 1 : kk(c); ','u32 k = c > 1 ? (c >> 1) * 2 : 1; if (ea & 15) k = 1; ']
EE=[E_[0].replace('u32 j','u32 j').replace(' b;',' (u32)t->d;').replace('N','n'),E_[1].replace(' b;',' (u32)t->d;').replace('N','n'),'i = i + k; ea = n > i ? ea + sz : (u32)t->d; i = i % n; ']
for b1,c_,e_ in itertools.product(BB,KC,EE):
   nc=NC[0].replace('t->n','n')
   fn='static inline u32 mk(DL* d, R* t, u32 x, u32 y, u32 e, u16 h, u16 g) { u32 n = t->n; %s u32 c = cnt; u32 num = 0, tot = 0; u64* p = d->list; u32 i = y; u32 ea = (u32)&t->d[y]; %s d->t = t; d->e = e; d->num = cnt; d->c = g; d->g = h; d->cnt = num; d->tot = tot; return tot; }\n'%(nc,'while (c) { @ }'.replace('@',b1+c_+SZ+D+e_))
   C('00b759a4','P1RP1Ljjjtt',HB+KF+fn+'void f(R* t, L* l, u32 x, u32 y, u32 e, u16 h, u16 g) { fn_00bc80a0(l, 0, 256); l->ea = t->f0; l->h8 = (t->sz + 15) >> 4; l->h30 = mk(&l->d, t, x, y, e, h, g); l->w24 = 4096; }')
if __name__=='__main__': r=par('00b759a4',F['00b759a4'],120); print([(x[0],int(re.search(r'_(\d+)\.cpp',x[2])[1])-900) for x in r[:12]])
