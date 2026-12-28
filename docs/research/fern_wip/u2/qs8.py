from qs7 import *
E='T e = a[i]; a[i] = a[j]; a[j] = e;'
F={'ptrx':A['ptrx'],'ptry':A['ptry'],
'xy':R((E,'T& x = a[i]; T& y = a[j]; T e = x; x = y; y = e;')),
'yx':R((E,'T& y = a[j]; T& x = a[i]; T e = x; x = y; y = e;'))}
for k,b in F.items():
    for nm,dd in (('',d),('w','struct W { int q; };\n'+d)):
        if nm and k!='ptrx': continue
        print(k+nm,end=' '); sweep('00e045b8',[(dd,b+Q)],0,560,1 if k in('ptrx','ptry') else 4,0)
