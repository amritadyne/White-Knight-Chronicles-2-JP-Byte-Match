import os,sys; sys.path.insert(0,os.environ['S'])
from go import *
a=sys.argv[1]; s=open(S+'/ee_10.cpp').read().replace('00ee1f48',a)
A=[l for l in s.split('\n') if 'inline void quickSortRecursive' in l][0]; print(A)
J=[]
for hd in ('(T* a, int d, int h, L less) {','(T* a, int d0, int h, L less) { int d = d0;','(T* a, int d, int h0, L less) { int h = h0;','(T* a, int d0, int h0, L less) { int d = d0; int h = h0;','(T* a, int d, int const h, L less) {','(T* a, int d0, int h0, L less) { int h = h0; int d = d0;'):
 for tl in ('d = j; } while (d < h);','d = j; } while (h > d);','d = j; } while (j < h);','d = j; } while (h > j);','if (j >= h) break; d = j; } while (1);','if (h <= j) break; d = j; } while (1);','d = j; if (!(h > d)) break; } while (1);'):
  for r in ('if (d < i)','if (i > d)'):
   for iv in ('if (i >= j) { if (i != j)','if (j <= i) { if (i != j)','if (j <= i) { if (j != i)'):
    for w2 in ('while (i >= j);','while (j <= i);'):
      for st in ('do { j = d; i = h;','for (;;) { j = d; i = h;'):
        b=A.replace('(T* a, int d, int h, L less) {',hd).replace('d = j; } while (d < h);',tl if st[0]=='d' else tl.replace('} while (','if (!(').replace(');',')) break; }')).replace('if (d < i)',r).replace('if (i >= j) { if (i != j)',iv).replace('while (i >= j);',w2).replace('do { j = d; i = h;',st)
        J.append((s.replace(A,b),(hd[7:30],tl,r,iv,w2,st)))
print(len(J)); random.seed(1); random.shuffle(J)
R=run(a,'quickSortRecursive',J[:700],HF,8)
