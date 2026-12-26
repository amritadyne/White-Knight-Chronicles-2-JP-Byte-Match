import pi3
from pi3 import *
FF={k:list(dict.fromkeys(v)) for k,v in F.items()}; F.clear()
a='00ace2e8'; b=FF[a][28]; print(b[b.index('inline void A::mv'):][:300]); L=[]
for d in ('E* p; E* q = b + j; p = b + i;','E *p, *q; q = b + j; p = b + i;','E* p = 0; E* q = b + j; p = b + i;','E *q, *p; q = b + j; p = b + i;'):
  for c in ('p != q','q != p','(u32)p != (u32)q','(u32)q != (u32)p','p - q != 0','!(p == q)'):
    y=b.replace('E* q = b + j; E* p = b + i;',d)
    for s in ('p != q','q != p'): 
        if s in y: y=y.replace(s,c); break
    L+=[y,y.replace('int d = i < j ? 1 : -1; '+d,d.split(';')[0]+'; int d = i < j ? 1 : -1;'+';'.join(d.split(';')[1:]) if d[:5] in('E* p;','E *p,','E *q,') else 'int d = i < j ? 1 : -1; '+d)]
F[a]=L
a='00accbb4'; L=[]
for i in (0,18):
  x=pi3.O[a]; x=list(dict.fromkeys(x))[(37,45)[i>0]]
  for sig in ('void shrink(u32) { u32 n = used;','void shrink(u32 n) {','void shrink(u32 m) { u32 n = m;','void shrink(u32) { u32 s, n = used;','void shrink(u32) { u32 n, s; n = used;','void shrink(u32) { B* b; u32 s; u32 n = used;','void shrink(u32) { u32 n = used; u32 s;','void shrink(const u32& m) { u32 n = m;'):
    y=x.replace('void shrink(u32) { u32 n = used;',sig)
    if ' s,' in sig or ' s;' in sig: y=y.replace('u32 s = b->sz;','s = b->sz;')
    if 'B* b;' in sig: y=y.replace('B* b = hd;','b = hd;')
    for u in ('u32 u = used;','@'):
        z=y if u!='@' else y.replace('u32 u = used; ','').replace('used = u -','used = used -')
        L+=[z,z.replace('u32 s = b->sz; u32 u = used;','u32 u = used; u32 s = b->sz;')]
F[a]=L
if __name__=='__main__': run(700)
