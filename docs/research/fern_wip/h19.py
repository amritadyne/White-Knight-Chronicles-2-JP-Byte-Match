from h18 import *
i=w2.index('Pt pt = p->nf();'); print(w2[i:i+130])
N1="  bool neg = false;\n"; L1="  for (u32 n = 0; !bad && n < 4; ++n)"
assert N1 in w2 and L1 in w2
Z=w2.replace(N1,'')
J=[(Z.replace(L1,"  bool neg;\n  for (u32 n = (neg = false, 0); !bad && n < 4; ++n)"),'a'),(Z.replace(L1,"  u32 n = 0;\n  bool neg = false;\n  for (; !bad && n < 4; ++n)"),'b'),
(Z.replace(L1,"  bool neg; u32 n;\n  for (n = 0, neg = false; !bad && n < 4; ++n)"),'c'),(Z.replace("  bool bad = false;\n","  bool bad = false;\n  bool neg = false;\n"),'d'),(Z.replace(L1,"  u32 n = 0, k_ = 0; bool neg = k_ != 0;\n  for (; !bad && n < 4; ++n)"),'e')]
ev(J,out='gw19')
