from h69 import *
b=open('build/try/ke/00462968.cpp').read(); T={}
P2='{ int j = hi; R* p = &M->list[j];'; A2='while (--j >= lo)'; assert P2 in b and A2 in b
R2=[('{ int j = hi - 1; int e = lo; R* p = &M->list[hi];','for (; j >= e; j--)'),('{ R* p = &M->list[hi];','int e; for (int j = hi - 1, e = lo; j >= e; j--)'),('{ int j, e; R* p = &M->list[hi];','e = lo; for (j = hi - 1; j >= e; j--)'),('{ int j; int e; j = hi - 1; e = lo; R* p = &M->list[hi];','for (; j >= e; j--)'),('{ int e = lo; int j = hi - 1; R* p = &M->list[hi];','for (; j >= e; j--)'),('{ R* p = &M->list[hi];','for (int j = hi - 1; j + 1 > lo; j--)'),('{ R* p = &M->list[hi];','for (int j = hi - 1; j - lo >= 0; j--)'),('{ R* p = &M->list[hi];','for (u32 j = hi - 1; (int)j >= lo; j--)'),('{ R* p = &M->list[hi];','for (int j = hi - 1; j >= (int)(u32)lo; j--)'),('{ int k = hi; R* p = &M->list[k];','for (int j = k - 1; j >= lo; j--)'),('{ int k = hi, e = lo; R* p = &M->list[k];','for (int j = k - 1; j >= e; j--)'),('{ int e = lo, k = hi; R* p = &M->list[k];','for (k--; k >= e; k--)'),('{ int k = hi, e = lo; R* p = &M->list[k];','for (k--; k >= e; k--)'),('{ int k = hi - 1, e = lo; R* p = &M->list[k + 1];','for (; k >= e; k--)'),('{ int k = hi - 1; R* p = &M->list[hi];','while (k >= lo) ')]
G=['if (!stub_0045e48c(m)) return 0;','bool r = false; if (!stub_0045e48c(m)) return r;','int r = 0; if (!stub_0045e48c(m)) return r;','if (!stub_0045e48c(m)) return false;','int r = 0; if (stub_0045e48c(m) == 0) return r;']
for (i,(u,v)),(g,gt) in itertools.product(enumerate(R2),enumerate(G)):
  T[f'{i}_{g}']=b.replace(P2,u).replace('R* q = p - 1; '+A2,'R* q = p - 1; '+v).replace(G[0],gt)
r=sorted(E3(0x462968,T)); print([(x[0],x[1]) for x in r[:14]], len(r), [x[2][-200:] for x in r if x[0]>1e8][:1])
sv(0x462968,T,1)
