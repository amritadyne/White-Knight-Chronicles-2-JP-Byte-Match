import nk1; from nk1 import *
O=opts(m)
O['t_w48']=['Bk*']+O['t_w48']; O['or']=[O['or'][15]]+O['or']
T=[x.rstrip(';')+';' for x in T1.split('; ')]
L=[]
for p in itertools.permutations(T): L.append(' '.join(p))
for p in itertools.permutations(['h->w4 = x;','b->lo = base;','h->cur = h->first = b;','b->hi = base + size;']): L.append(' '.join(p)); L.append(' '.join(p).replace('h->cur = h->first','h->first = h->cur'))
O['tl']=[T1]+L
O['hp']=['Bk* first; u32 w4, w8; Bk* cur;','void* first; u32 w4, w8; Bk* cur;','Bk* first; u32 w4, w8; void* cur;','Bk* first; Bk* w4; u32 w8; Bk* cur;','Bk* first; int w4, w8; Bk* cur;','struct { Bk* first; u32 w4; }; u32 w8; Bk* cur;']
O['sg']=['Hp* h, u32 base, u32 size, u32 x','Hp* h, u32 base, int size, u32 x','Hp& h_, u32 base, u32 size, u32 x','THIS']
def b3(o):
  t=b1(o).replace('Bk* first; u32 w4, w8; Bk* cur;',o['hp'])
  if '&' in o['sg']: t=t.replace('void f(Hp* h, u32 base, u32 size, u32 x) {','void f2(Hp& h_, u32 base, u32 size, u32 x) { Hp* h = &h_;').replace('f2(','inl(').replace('void inl','static inline void inl')+'\nvoid f(Hp* h, u32 base, u32 size, u32 x) { inl(*h, base, size, x); }'
  elif o['sg']!='THIS': t=t.replace('Hp* h, u32 base, u32 size, u32 x',o['sg'])
  return t
if __name__=='__main__':
  alt('00b89f90','P2Hpjjj',b3,O,rounds=8,pairs=350)
