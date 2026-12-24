import mr6; from mr6 import RB2,PRS,VS
from mab import *
F.clear()
from mam import main
import itertools as it,random
for a,fl in (('00b23b30',('f36','f48','f40','f44')),('00b23a90 00b23cfc',('f36','f52','f40','f44','f48')),('00b23d9c 00b23e40',('f36','f56','f40','f44','f48','f52'))):
 P=[]
 n=len(fl)
 X=[]
 srt=sorted(fl)
 for k in range(n):
  X.append(tuple(srt[k:]+srt[:k])); X.append(tuple(fl[k:]+fl[:k]))
 rest=[x for x in srt if x!=srt[-1]]
 for i in range(n): X.append(tuple(rest[:i]+[srt[-1]]+rest[i:]))
 X+=[tuple(reversed(x)) for x in X[:]]
 # last group as sub-objects
 X=list(dict.fromkeys(X))
 for v in VS:
  for ob in X:
   P.append(RB2%PRS[1]+v+'struct Mi : Ro { u32 f16, f20; V3 v; virtual void v0(); Mi() : f16(0), f20(0) {} }; struct De : Mi { u32 %s; virtual void v0(); De(); };\nDe::De() { %s }'%(', '.join(srt),' '.join('%s = 0;'%x for x in ob)))
  P.append(RB2%PRS[1]+v+'struct Mi : Ro { u32 f16, f20; V3 v; virtual void v0(); Mi() : f16(0), f20(0) {} }; struct De : Mi { u32 %s; virtual void v0(); De(); };\nDe::De() : %s {}'%(', '.join(srt),', '.join('%s(0)'%x for x in srt)))
  P.append(RB2%PRS[1]+v+'struct Mi : Ro { u32 f16, f20; V3 v; virtual void v0(); Mi() : f16(0), f20(0) {} }; struct De : Mi { u32 f36; u32 a[%d]; virtual void v0(); De(); };\nDe::De() { f36 = 0; a[%d] = 0; for (int i = 0; i < %d; i++) a[i] = 0; }'%(n-1,n-2,n-2))
  P.append(P[-1].replace('f36 = 0; a[%d] = 0;'%(n-2),'a[%d] = 0; f36 = 0;'%(n-2)))
  P.append(RB2%PRS[1]+v+'struct Mi : Ro { u32 f16, f20; V3 v; virtual void v0(); Mi() : f16(0), f20(0) {} }; struct De : Mi { u32 f36; u32 a[%d]; virtual void v0(); De(); };\nDe::De() { f36 = 0; for (int i = 0; i < %d; i++) a[i] = 0; }'%(n-1,n-1))
 K(a,'De','v',*P)
if __name__=='__main__': main()
