import mr2
from mab import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
OLD='struct Ro { int rc; Ro() { fn_00b2dde8(this); } virtual void v0(); };\n'
N=['struct Rb { int rc; Rb() __asm__("fn_00b2dde8"); virtual void v0(); };\nstruct Ro : Rb { Ro() {} virtual void v0(); };\n','struct Rb { int rc; Rb(); virtual void v0(); };\nstruct Ro : Rb { Ro() {} virtual void v0(); };\n','struct Rb { int rc; Rb(); virtual void v0(); };\nstruct Ro : Rb { virtual void v0(); };\n']
for a,L in O.items():
    if a=='00b2b1b0': continue
    F[a]=[(k+'n%d'%i,s.replace(OLD,n)) for k,s in L for i,n in enumerate(N)]
if __name__=='__main__': main()
