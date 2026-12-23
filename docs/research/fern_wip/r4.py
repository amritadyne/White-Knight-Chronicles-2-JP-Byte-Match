import r3; from r3 import *
b1=dict(F['00b1d394'])['f00']; bz=dict(F['00b1d394'])['c00']; F.clear()
D0='bool fn_00ae4d4c(Rd*, u16*, u16*, u16*);'
assert D0 in b1
for n,b in (('f',b1),('c',bz)):
  for k,(d,ty) in enumerate(((D0.replace('u16*','void*'),'u16 k, b, x;'),(D0.replace('u16*','s16*'),'u16 k, b, x;'),(D0,'s16 k, b, x;'),(D0.replace('Rd*, u16*, u16*, u16*','Rd*, int*, u16*, u16*'),'u16 k, b, x;'))):
    t=b.replace(D0,d).replace('u16 k, b, x;',ty)
    if k==1: t=t.replace('(r, &k, &x, &b)','(r, (s16*)&k, (s16*)&x, (s16*)&b)')
    if k==2: t=t.replace('(r, &k, &x, &b)','(r, (u16*)&k, (u16*)&x, (u16*)&b)')
    if k==3: t=t.replace('(r, &k, &x, &b)','(r, (int*)&k, &x, &b)')
    F.setdefault('00b1d394',[]).append((n+str(k),t))
if __name__=='__main__': main()
