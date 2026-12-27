from nb import *
N('00b1793c','00b17b78',[[('case 31:','case 51:'),('char x[16]','char x[28]')]])
N('00b5159c','00b55028',[[],[('Pn$<S8$> a; T$(Rx$* p','Px$<S8$> a; T$(Rx$* p')]])
N('00b2b1b0','00b2aec8',[[('void f(Pl$* p, u32 h) {','struct Hd$ { Pl$* q; }; void f(Hd$* z, u32 h) { Pl$* p = z->q;'),('_Z10f$P11Pl$j','_Z10f$P11Hd$j')]])
Z='struct Cv$ : B0$ { int f24, f28, f2c; Cv$(); virtual ~Cv$(); };\nCv$::Cv$() { f2c = 0; f28 = 0; f24 = 0; }'
def z(n,o,t='int'): return [(Z,'struct Cv$ : B0$ { %s %s; Cv$(); virtual ~Cv$(); };\nCv$::Cv$() { %s }'%(t,', '.join('g%d'%i for i in range(n)),' '.join('g%d = 0;'%i for i in o)))]
import itertools
for a in ['00b23cfc','00b23a90']: N(a,'00b23bcc',[z(5,o) for o in [(0,1,2,3,4),(4,3,2,1,0)]])
