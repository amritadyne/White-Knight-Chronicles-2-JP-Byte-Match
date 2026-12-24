import mr4; from mr4 import N,PRS,VS
from mr1 import G8
from mab import *
F.clear()
from mam import main
import itertools as it
R1='struct Rb { int rc; Rb() __asm__("fn_00b2dde8"); virtual void v0(); };\n'
PRS=['struct Pr { u32 a, b; Pr() : a(0), b(0) {} };\n','struct Pr { u32 a, b; Pr() { b = 0; a = 0; } };\n']+PRS
RP=R1+'%sstruct Ro : Rb { Pr p; Ro() {} virtual void v0(); };\n'
K('00b69540 00b696b0','De','v',*[RP%pr+x for pr in PRS for x in ('struct Mi : Ro { Mi() {} virtual void v0(); }; struct De : Mi { int f16; virtual void v0(); De(); };\nDe::De() { f16 = 0; }','struct Mi : Ro { Mi() {} virtual void v0(); }; struct De : Mi { int f16; virtual void v0(); De(); };\nDe::De() : f16(0) {}')])
P=[]
for ro in ('Ro(int c_, int d_) : d(d_), c(c_) {}','Ro(int c_, int d_) { c = c_; d = d_; }','Ro(int d_, int c_) : d(d_), c(c_) {}','Ro(int d_, int c_) { c = c_; d = d_; }','Ro(int d_, int c_) { d = d_; c = c_; }'):
 for mi in ('Mi(int c_, int d_)','Mi(int d_, int c_)'):
  for de in ('u32 k_, int c, int d',):
   rd=ro.startswith('Ro(int d'); md=mi.startswith('Mi(int d')
   for j in ('{ k = h(k_); }',):
    for h_ in (G8,G8.replace('static inline u32 h(u32 x) {','static inline u32 h(u32 x) { u32 r;').replace('return 6; }\n','r = 6; return r; }\n')):
     P.append(R1+'struct Ro : Rb { int d, c; %s virtual void v0(); };\nstruct Mi : Ro { %s : Ro(%s) {} virtual void v0(); };\n'%(ro,mi,'d_, c_' if rd else 'c_, d_')+h_+'struct De : Mi { u32 k; virtual void v0(); De(u32, int, int); };\nDe::De(%s) : Mi(%s) %s'%(de,'d, c' if md else 'c, d',j))
     P.append(R1+'struct Ro : Rb { int d, c; Ro() {} virtual void v0(); };\nstruct Mi : Ro { %s { c = c_; d = d_; } virtual void v0(); };\n'%mi+h_+'struct De : Mi { u32 k; virtual void v0(); De(u32, int, int); };\nDe::De(%s) : Mi(%s) %s'%(de,'d, c' if md else 'c, d',j))
K('00b4b034 00b4aecc','De','jii',*P)
for a,fl in (('00b23b30',('f36','f48','f40','f44')),('00b23a90 00b23cfc',('f36','f52','f40','f44','f48')),('00b23d9c 00b23e40',('f36','f56','f40','f44','f48','f52'))):
 P=[]
 for pr in PRS:
   for v in VS:
    for ob in (fl,sorted(fl),(fl[1],fl[0])+fl[2:],(fl[0],)+fl[2:]+(fl[1],)):
     for m in ('u32 f16, f20; V3 v; virtual void v0(); Mi() : f16(0), f20(0) {} }; struct De : Mi { ','u32 f16, f20; virtual void v0(); Mi() : f16(0), f20(0) {} }; struct De : Mi { V3 v; '):
      P.append(RP%pr+v+'struct Mi : Ro { %su32 %s; virtual void v0(); De(); };\nDe::De() { %s }'%(m,', '.join(sorted(fl)),' '.join('%s = 0;'%x for x in ob)))
 K(a,'De','v',*P)
if __name__=='__main__': main()
