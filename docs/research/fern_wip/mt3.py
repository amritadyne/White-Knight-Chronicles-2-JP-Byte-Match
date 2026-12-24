from mt1 import *
F.clear()
from mam import main
BO=[]
ns=['((h->n << 4) & 0xff0)']; ts=['h->t']; s8=['((s & 255) << 8)']
V1=[]
for n in ns:
 for t in ts:
  for s_ in s8: V1+=['%s | (%s | %s)'%(s_,n,t),'%s | (%s | %s)'%(s_,t,n),'(%s | %s) | %s'%(n,t,s_),'(%s | %s) | %s'%(t,n,s_)]
V2=['((o & 0x7fffffff) + h->o) | (o & 0x80000000)','(h->o + (o & 0x7fffffff)) | (o & 0x80000000)','(o & 0x80000000) | ((o & 0x7fffffff) + h->o)','(o & 0x80000000) | (h->o + (o & 0x7fffffff))']
R=[('(h->i * 4 + 5952) | 0x40000','(h->i * 4 + 5760) | 0x40000')]
for a in V1:
 for b in V2:
  for r1,r2 in R:
   D=dict(v1='u32 v1 = %s;'%a,v2='u32 v2 = %s;'%b,r1='u32 r1 = %s;'%r1,r2='u32 r2 = %s;'%r2,k='u32 k = h->i * 4;',n='u32 n = h->n;',t='u32 tt = h->t;',bb='u32 bb = h->o;',s1='u32 s1 = (s & 255) << 8;',o1='u32 o1 = o & 0x7fffffff;',o2='u32 o2 = o & 0x80000000;')
   for pm,sub in ((('v1','v2','r1','r2'),0),(('v1','v2','r2','r1'),0),(('v1','r1','v2','r2'),0),(('v1','r2','v2','r1'),0),(('s1','v1','v2','r1','r2'),1),(('s1','o1','o2','v1','v2','r1','r2'),2),(('s1','o2','o1','v1','v2','r1','r2'),2),(('k','v1','v2','r1','r2'),3),(('k','v1','r1','v2','r2'),3),(('k','n','t','bb','v1','v2','r1','r2'),4),(('n','t','bb','v1','v2','r1','r2'),5)):
    q=' '.join(D[x] for x in pm)
    if sub in(1,2):
      q=q.replace('v1 = ','v1 = ',1); i=q.index('u32 v1'); q=q[:i]+q[i:].replace('((s & 255) << 8)','s1')
      if sub==2: i=q.index('u32 v1'); q=q[:i]+q[i:].replace('(o & 0x7fffffff)','o1').replace('(o & 0x80000000)','o2')
    if sub in (3,4): i=q.index('u32 v1'); q=q[:i]+q[i:].replace('h->i * 4','k')
    if sub in (4,5): i=q.index('u32 v1'); q=q[:i]+q[i:].replace('h->n','n').replace('h->t','tt').replace('h->o','bb')
    for w in ('u32* p = c->p; u32* q = p + 2; c->p = q + 2; p[1] = v1; p[0] = r1; q[1] = v2; q[0] = r2;','u32* p = c->p; p[0] = r1; p[1] = v1; p += 2; p[0] = r2; p[1] = v2; c->p = p + 2;','u32* p = c->p; p[1] = v1; p[0] = r1; p += 2; p[1] = v2; p[0] = r2; p += 2; c->p = p;'):
     BO.append(CB%''+'void f(T* t, Cb* c, Hv* h, u32 s, u32 o) { %s %s %s }'%(SS,q,w))
if __name__=='__main__':
 C('00b40f7c','P1TP2CbP2Hvjj',*BO); main()
