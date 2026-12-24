import mt3; from mt3 import BO as B0
from mab import *
F.clear()
from mam import main
b=B0[133]; BO=[]
hd,bd=b.split('{ t->a[',1)
N='((h->n << 4) & 0xff0)'
for tt in ('signed char n; u8 t, o;','signed char n, t; u8 o;','signed char n, t, o;','char n, t, o;'):
 for cp in ('h->t','(h->t & 255)','(u8)h->t','(int)h->t'):
  for sm in ('((s & 255) << 8)','((s << 8) & 0xff00)','((u32)(u8)s << 8)','((u8)s << 8)'):
   for om in ('(o & 0x80000000)','(o & ~0x7fffffff)','((o >> 31) << 31)'):
    x=b.replace('signed char n; u8 t, o;',tt).replace('((s & 255) << 8)',sm).replace('(o & 0x80000000)',om)
    i=x.index('u32 v1'); y=x[:i]+x[i:].replace('h->t',cp)
    if tt!='signed char n; u8 t, o;' and 'h->o' in y: y=y.replace('h->o','(u8)h->o')
    BO.append(y)
C('00b40f7c','P1TP2CbP2Hvjj',*BO)
if __name__=='__main__': main()
