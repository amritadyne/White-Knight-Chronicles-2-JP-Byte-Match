from h69 import *
b=open('docs/research/fern_wip/vmath3/near_00462968.cpp').read().replace('&(&M->list[0])[lo]','&M->list[lo]'); T={}
A1='for (int i = lo + 1; i <= hi; i++)'; A2='for (int j = hi - 1; j >= lo; j--)'
assert A1 in b and A2 in b
P1='{ R* p = &M->list[lo];'; P2='{ R* p = &M->list[hi];'; assert P1 in b and P2 in b
R1=[(P1,A1),('{ int s = lo; R* p = &M->list[s];','for (int i = s + 1; i <= hi; i++)'),('{ int i = lo; R* p = &M->list[i++];','for (; i <= hi; i++)'),('{ int i = lo; R* p = &M->list[i]; i++;','for (; i <= hi; i++)'),('{ int i = lo + 1; R* p = &M->list[i - 1];','for (; i <= hi; i++)'),('{ int i = lo; R* p = &M->list[i];','while (++i <= hi)'),('{ int i = lo + 1; R* p = &M->list[lo];','for (; i <= hi; i++)')]
R2=[(P2,A2),(P2,'for (int j = hi - 1; j >= s; j--)'),('{ int j = hi; R* p = &M->list[j];','while (--j >= lo)'),('{ int j = hi - 1; R* p = &M->list[hi];','for (; j >= lo; j--)'),('{ int j = hi; R* p = &M->list[j]; j--;','for (; j >= lo; j--)'),('{ int e = lo; R* p = &M->list[hi];','for (int j = hi - 1; j >= e; j--)')]
OD=['int lo = 0; int hi = m->n - 1;','int hi = m->n - 1; int lo = 0;']
for (i,(x,y)),(j,(u,v)),(k,o),s0,sw in itertools.product(enumerate(R1),enumerate(R2),enumerate(OD),(0,1),('u8 sw','bool sw')):
  c=b.replace(P1,x).replace(A1,y).replace(P2,u).replace(A2,v).replace(OD[0],o).replace('u8 sw',sw)
  if j==1 or s0:
    if j!=1: continue
    c=c.replace('sw = false;','sw = false; int s = lo;' if not s0 else 'int s = lo; sw = false;',1).replace('{ int s = lo; R* p','{ R* p')
  T[f'{i}{j}{k}{s0}{sw[0]}']=c
r=sorted(E3(0x462968,T)); print([(x[0],x[1]) for x in r[:6]], len(r), [x[2][-200:] for x in r if x[0]>1e8][:1])
sv(0x462968,T,1)
open('build/try/ke/s_ok.cpp','w').write(T['1200u'])
