import os; S=os.environ['S']; from kp import *
s=open(S+'/n286.py').read(); exec(s[:s.index('\nM=[')])
E=lambda i:'g_om_X[%d].flush()'%i
BB=['if (l) { %s if (l) { %s } }'%(A01,X[2]),'if (l) { %s for (int i = 2; i < 3; ++i) g_om_X[i].flush(); }'%A01,'if (l) { %s do { %s l = false; } while (l); }'%(A01,X[2]),
'l && (%s, %s, %s, true);'%(E(0),E(1),E(2)),'if (l) { %s, %s, %s; }'%(E(0),E(1),E(2)),'if (l) { %s Os_X* p = &g_om_X[2]; if (p) p->flush(); }'%A01,
'if (l) { %s { Lz_X z; %s } }'%(A01,X[2]),'if (l) { %s try { %s } catch (...) { throw; } }'%(A01,X[2]),'if (l) { try { %s } catch (...) { throw; } }'%A,
'if (l) { %s int e = %s.fail(); if (e) e = 0; }'%(A01,E(2)),'if (l) { %s Os_X& o = %s; if (&o != &g_om_X[2]) o.flush(); }'%(A01,E(2)),
'if (l) { %s Os_X* o = &%s; if (o == 0) fn_00b975e8(1); }'%(A01,E(2)),'if (l) { %s Os_X* o = &%s; while (o == 0) fn_00b975e8(1); }'%(A01,E(2)),
'bool m = l; if (l) { %s } if (m) { %s }'%(A01,X[2]),'if (l) { %s } else return; %s'%(A01,X[2]),'if (l) { %s } else goto e; %s e:;'%(A01,X[2]),'if (l) { %s } if (l) { %s } if (l) { l = false; }'%(A01,X[2]),
'if (l) { %s } if (l) { %s } else l = true; if (l) return;'%(A01,X[2]),'if (l) { %s } if (l) { %s } if (this == 0) return;'%(A01,X[2]),'if (l) { %s } if (l) { %s Lz_X z; }'%(A01,X[2]),'if (l) { %s } if (l) { Lz_X z; %s }'%(A01,X[2]),
'if (l) { %s } Lz_X z; if (l) { %s }'%(A01,X[2]),'Lz_X z; if (l) { %s } if (l) { %s }'%(A01,X[2]),'if (l) { %s } if (l) { %s g_om_X[2].fail(); }'%(A01,X[2])]
Lz='struct Lz_X { int k; Lz_X() : k(9) {} ~Lz_X() { if (k < 8) fn_00b975e8(k); } };\n'
J=[]
for b in range(len(BB)):
 for f in (0,1,3,7,14,15):
    J.append(((hd.replace(F,FL[f])+Lz+'W_X::~W_X() { bool l; '+C+' '+BB[b]+' }\n').replace('_X','_00bb3d74'),(b,f)))

for w in ((6,0),(21,0),(13,1)): open(S+'/wz_%d.cpp'%w[0],'w').write([j[0] for j in J if j[1]==w][0])
import trc; trc.go([j for j in J if j[1] in((6,0),(21,0),(22,0))])
