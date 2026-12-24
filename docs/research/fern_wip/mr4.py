import mr3; from mr3 import N
from mr1 import G8
from mab import *
F.clear()
from mam import main
import itertools as it
RB=N[0]
PRS=['struct Pb { u32 a, b; Pb() : a(0), b(0) {} };\nstruct Pr : Pb { Pr() {} };\n','struct Pb { u32 a, b; Pb() { b = 0; a = 0; } };\nstruct Pr : Pb { Pr() {} };\n','struct Pb { u32 a, b; Pb() { a = 0; b = 0; } };\nstruct Pr : Pb { };\n','struct Pr { u32 a, b; void cl() { b = 0; a = 0; } Pr() { cl(); } };\n','struct Pr { u32 a, b; void cl() { a = 0; b = 0; } Pr() { cl(); } };\n']
K('00b69540 00b696b0','De','v',*[RB+pr+x for pr in PRS for x in ('struct Mi : Ro { Pr p; virtual void v0(); Mi() {} }; struct De : Mi { int f16; virtual void v0(); De(); };\nDe::De() { f16 = 0; }','struct Mi : Ro { Pr p; virtual void v0(); Mi() {} }; struct De : Mi { int f16; virtual void v0(); De(); };\nDe::De() : f16(0) {}','struct Mi : Ro { Pr p; virtual void v0(); Mi() {} }; struct De : Mi { struct A { int v; A() : v(0) {} } f16; virtual void v0(); De(); };\nDe::De() {}')])
R2='struct Rb { int rc; Rb() __asm__("fn_00b2dde8"); virtual void v0(); };\nstruct Ro : Rb { int d, c; Ro(int c_, int d_) %s virtual void v0(); };\nstruct Mi : Ro { Mi(int c_, int d_) : Ro(c_, d_) {} virtual void v0(); };\n'
K('00b4b034 00b4aecc','De','jii',*[R2%i+G8+'struct De : Mi { u32 k; virtual void v0(); De(u32, int, int); };\nDe::De(u32 k_, int c, int d) %s'%j for i in (': d(d_), c(c_) {}','{ c = c_; d = d_; }','{ d = d_; c = c_; }') for j in (': Mi(c, d) { k = h(k_); }',': Mi(c, d), k(h(k_)) {}')])
VS=['struct V3 { u32 a, b, c; V3() : a(0), b(0), c(0) {} };\n','struct V3 { u32 a, b, c; V3() { c = 0; a = 0; b = 0; } };\n']
for a,fl in (('00b23b30',('f36','f48','f40','f44')),('00b23a90 00b23cfc',('f36','f52','f40','f44','f48')),('00b23d9c 00b23e40',('f36','f56','f40','f44','f48','f52'))):
 P=[]
 for pr in PRS:
   for v in VS:
    for ob in (fl,sorted(fl),(fl[1],fl[0])+fl[2:],(fl[0],)+fl[2:]+(fl[1],)):
     for m in ('u32 f16, f20; V3 v; virtual void v0(); Mi() : f16(0), f20(0) {} }; struct De : Mi { ',):
      P.append(RB+pr+v+'struct Mi : Ro { Pr p; %su32 %s; virtual void v0(); De(); };\nDe::De() { %s }'%(m,', '.join(sorted(fl)),' '.join('%s = 0;'%x for x in ob)))
 K(a,'De','v',*P)
L3='struct L3 { u32 n; u32 a, b; L3() %s };\n'
P=[]
for l in (': n(0), a(0), b(0) {}','{ a = 0; b = 0; n = 0; }','{ n = 0; a = 0; b = 0; }'):
 for l2 in ('struct L4 { u32 n; Pr p; L4() : n(0) {} };\n','struct L4 { u32 n; Pr p; L4() { n = 0; } };\n',L3.replace('L3','L4')%l):
  for pr in PRS[:2]:
   for o in ('f8 = 1; f12 = 1; f16 = 1; f20 = 0; f24 = 0; f28 = 0; f32 = 0; f36 = 6; f40 = 2; f44 = -1.5f;','f36 = 6; f44 = -1.5f; f16 = 1; f32 = 0; f40 = 2; f8 = 1; f12 = 1; f20 = 0; f24 = 0; f28 = 0;'):
    for od in ('De::De() { %s }'%o,'De::De() : f8(1), f12(1), f16(1), f20(0), f24(0), f28(0), f32(0), f36(6), f40(2), f44(-1.5f) {}'):
     P.append(RB.replace('struct Ro : Rb { Ro() {} virtual void v0(); };\n','')+pr+l2+'struct Ro : Rb { Ro() {} virtual void v0(); };\nstruct De : Ro { int f8, f12, f16, f20, f24, f28, f32, f36, f40; float f44; L4 l; virtual void v0(); De(); };\n'+od)
K('00b0c440 00b0c4dc','De','v',*P)
if __name__=='__main__': main()
