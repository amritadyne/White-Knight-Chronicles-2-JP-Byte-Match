import mr1; from mr1 import G8,F as F1
from mab import *
A1={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
import itertools as it
B0='extern "C" void fn_00b2dde8(void*);\n'
ROS=['struct Ro { int rc; Ro() { fn_00b2dde8(this); } virtual void v0(); };\n']
PRS=['struct Pr { u32 a, b; Pr() : a(0), b(0) {} };\n','struct Pr { u32 a, b; Pr() { b = 0; a = 0; } };\n']
VS=['struct V3 { u32 a, b, c; V3() : a(0), b(0), c(0) {} };\n','struct V3 { u32 a, b, c; V3() { c = 0; a = 0; b = 0; } };\n']
EX2='struct Mid2 {};\n'
def ctor(ads,args,sig,srcs): K(ads,'De',args,*srcs)
K('00b69540 00b696b0','De','v',*[B0+ro+pr+x for ro in ROS for pr in PRS for x in ('struct Mi : Ro { Pr p; virtual void v0(); Mi() {} }; struct De : Mi { int f16; virtual void v0(); De(); };\nDe::De() { f16 = 0; }','struct Mi : Ro { Pr p; virtual void v0(); }; struct De : Mi { int f16; virtual void v0(); De(); };\nDe::De() : f16(0) {}')])
K('00b4b034 00b4aecc','De','jii',*[B0+ro+G8+'struct Mi : Ro { int d, c; virtual void v0(); Mi(int c_, int d_) %s }; struct De : Mi { u32 k; virtual void v0(); De(u32, int, int); };\nDe::De(u32 k_, int c, int d) %s'%(i,j) for ro in ROS for i in (': d(d_), c(c_) {}','{ c = c_; d = d_; }','{ d = d_; c = c_; }') for j in (': Mi(c, d) { k = h(k_); }',': Mi(c, d), k(h(k_)) {}')])
for a,fl in (('00b23b30',('f36','f48','f40','f44')),('00b23a90 00b23cfc',('f36','f52','f40','f44','f48')),('00b23d9c 00b23e40',('f36','f56','f40','f44','f48','f52'))):
 P=[]
 for ro in ROS:
  for pr in PRS:
   for v in VS:
    for m in ('u32 f16, f20; V3 v; virtual void v0(); Mi() : f16(0), f20(0) {} }; struct De : Mi { ','u32 f16, f20; virtual void v0(); Mi() : f16(0), f20(0) {} }; struct De : Mi { V3 v; '):
     for ob in (fl,sorted(fl),(fl[1],fl[0])+fl[2:]):
      P.append(B0+ro+pr+v+'struct Mi : Ro { Pr p; %su32 %s; virtual void v0(); De(); };\nDe::De() { %s }'%(m,', '.join(sorted(fl)),' '.join('%s = 0;'%x for x in ob)))
 K(a,'De','v',*P)
P=[]
for ro in ROS:
 for pr in PRS:
  for o in ('f48 = 0; f36 = 6; f44 = -1.5f; f16 = 1; f32 = 0; f40 = 2; f8 = 1; f12 = 1; f20 = 0; f24 = 0; f28 = 0;','f8 = 1; f12 = 1; f16 = 1; f20 = 0; f24 = 0; f28 = 0; f32 = 0; f36 = 6; f40 = 2; f44 = -1.5f; f48 = 0;','f16 = 1; f32 = 0; f40 = 2; f8 = 1; f12 = 1; f20 = 0; f24 = 0; f28 = 0; f36 = 6; f44 = -1.5f; f48 = 0;'):
   P.append(B0+ro+pr+'struct De : Ro { int f8, f12, f16, f20, f24, f28, f32, f36, f40; float f44; int f48; Pr p; virtual void v0(); De(); };\nDe::De() { %s }'%o)
K('00b0c440 00b0c4dc','De','v',*P)
F['00b2b1b0']=[(k+str(i),s.replace('struct Pl {',x)) for k,s in A1['00b2b1b0'] for i,x in enumerate(('struct Pl {',))]
F['00b2b1b0']=[(k,s.replace('Pl** pp','Ph* pp').replace('Pl* p = *pp;','').replace('p->at(p->fi(h))','pp->p->at(pp->p->fi(h))').replace('void f(Ph','struct Ph { Pl* p; };\nvoid f(Ph').replace('PP2Plj','P2Phj')) for k,s in F['00b2b1b0']]+F['00b2b1b0']
if __name__=='__main__': main()
