from ie2 import *
init('00e5c8e4',B1(I1)); print(gmk.FL, comp.__module__)
o=O_(B1(I1)); print(';'.join(l for l in o if not l.startswith(('std','ld')))); 
o=comp(Y,B1(I1),'-O1 -fno-strict-aliasing -fno-exceptions'.split()); print(len(o))
o=comp(Y,B1(I1),'-O2 -fno-strict-aliasing -fno-exceptions -fno-rename-registers'.split()); print(len(o),len(T_()))
