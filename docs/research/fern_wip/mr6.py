import mr5; from mr5 import R1,PRS,VS
from mr1 import G8
from mab import *
F.clear()
from mam import main
import itertools as it
P=[]
mp=(6,1,2,3,4,5,6,7)
HS=[G8,'static inline u32 h(u32 x) { u32 r; switch (x) { %s default: r = 6; break; } return r; }\n'%' '.join('case %d: r = %d; break;'%(i,v) for i,v in enumerate(mp)),'static inline u32 h(u32 x) { u32 r = 6; switch (x) { %s } return r; }\n'%' '.join('case %d: r = %d; break;'%(i,v) for i,v in enumerate(mp)),'static inline u32 h(int x) { switch (x) { %s default: return 6; } }\n'%' '.join('case %d: return %d;'%(i,v) for i,v in enumerate(mp))]
for h_ in HS:
 for ro in ('struct Ro : Rb { int d, c; Ro(int c_, int d_) { c = c_; d = d_; } virtual void v0(); };\nstruct Mi : Ro { Mi(int c_, int d_) : Ro(c_, d_) {} virtual void v0(); };\n','struct Ro : Rb { int d, c; Ro(int c_, int d_) { c = c_; d = d_; } virtual void v0(); };\nstruct Mi : Ro { u32 k; Mi(u32 k_, int c_, int d_) : Ro(c_, d_) {} virtual void v0(); };\n','struct Ro : Rb { int d, c; Ro(int c_, int d_) { c = c_; d = d_; } virtual void v0(); };\nstruct Mi : Ro { int a; Mi(int& c_, int& d_) : Ro(c_, d_) {} virtual void v0(); };\n','struct Ro : Rb { int d, c; Ro(const int& c_, const int& d_) { c = c_; d = d_; } virtual void v0(); };\nstruct Mi : Ro { Mi(const int& c_, const int& d_) : Ro(c_, d_) {} virtual void v0(); };\n','struct Ro : Rb { int d; void* c; Ro(void* c_, int d_) { c = c_; d = d_; } virtual void v0(); };\nstruct Mi : Ro { Mi(void* c_, int d_) : Ro(c_, d_) {} virtual void v0(); };\n','struct Ro : Rb { int d, c; Ro(int c_, int d_) { c = c_; set(d_); } void set(int x) { d = x; } virtual void v0(); };\nstruct Mi : Ro { Mi(int c_, int d_) : Ro(c_, d_) {} virtual void v0(); };\n'):
  for bd in ('De::De(u32 k_, TC c, int d) : Mi(KK c, d) { k = h(k_); }','De::De(u32 k_, TC c, int d) : Mi(KK c, d) { u32 q = h(k_); k = q; }','De::De(u32 k_, TC c, int d) : Mi(KK c, d) { k = k_; k = h(k_); }'):
   kk='u32 k; Mi(u32' in ro
   v='void* c;' in ro
   if 'int a; Mi' in ro: continue
   P.append((v,R1+ro+h_+'struct De : Mi { %s virtual void v0(); De(u32, %s, int); };\n'%('' if kk else 'u32 k;','void*' if v else 'int')+bd.replace('KK','k_,' if kk else '').replace('TC','void*' if v else 'int')))
K('00b4b034 00b4aecc','De','jii',*[p for v,p in P if not v])
K('00b4b034 00b4aecc','De','jPvi',*[p for v,p in P if v])
RB2=R1+'%sstruct Ro : Rb, Pr { Ro() {} virtual void v0(); };\n'
for a,fl in (('00b23b30',('f36','f48','f40','f44')),('00b23a90 00b23cfc',('f36','f52','f40','f44','f48')),('00b23d9c 00b23e40',('f36','f56','f40','f44','f48','f52'))):
 P=[]
 for pr in PRS[:2]:
   for v in VS:
    for ob in (fl,sorted(fl),(fl[1],fl[0])+fl[2:],(fl[0],)+fl[2:]+(fl[1],)):
     for m in ('u32 f16, f20; V3 v; virtual void v0(); Mi() : f16(0), f20(0) {} }; struct De : Mi { ','u32 f16, f20; V3 v; virtual void v0(); Mi() { f16 = 0; f20 = 0; } }; struct De : Mi { ','u32 f16, f20; virtual void v0(); Mi() : f16(0), f20(0) {} }; struct De : Mi { V3 v; '):
      P.append(RB2%pr+v+'struct Mi : Ro { %su32 %s; virtual void v0(); De(); };\nDe::De() { %s }'%(m,', '.join(sorted(fl)),' '.join('%s = 0;'%x for x in ob)))
 K(a,'De','v',*P)
if __name__=='__main__': main()
