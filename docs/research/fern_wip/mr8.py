import mr6; from mr6 import RB2
from mab import *
F.clear()
from mam import main
import itertools as it
PR=['struct Pr { u32 a, b; Pr() { b = 0; a = 0; } };\n','struct Pr { u32 a, b; void cl() { b = 0; a = 0; } Pr() { cl(); } };\n','struct Pr { u32 a; u32* b; Pr() { b = 0; a = 0; } };\n']
VB=['a = 0; b = 0; c = 0;','c = 0; b = 0; a = 0;','a = 0; c = 0; b = 0;','b = 0; a = 0; c = 0;']
VV=['struct V3 { u32 a, b, c; V3() { %s } };\n','struct Vx { u32 a, b, c; Vx() { %s } };\nstruct V3 : Vx { V3() {} };\n','struct V3 { u32 a, b, c; void cl() { %s } V3() { cl(); } };\n']
MI=['Mi() : f16(0), f20(0) {}','Mi() { f20 = 0; f16 = 0; }','Mi() { f16 = 0; f20 = 0; }','void cl() { f20 = 0; f16 = 0; } Mi() { cl(); }']
for a,fl in (('00b23b30',('f48','f40','f44','f36')),('00b23d9c',('f56','f40','f44','f48','f52','f36'))):
 P=[]
 for pr in PR:
  for vv in VV:
   for vb in VB:
    for mi in MI:
     for de in ('De::De() { %s }','void De::cl() { %s }\nDe::De() { cl(); }'):
      if vb!=VB[0] and mi!=MI[0]: continue
      P.append(RB2%pr+vv%vb+'struct Mi : Ro { u32 f16, f20; V3 v; virtual void v0(); %s }; struct De : Mi { u32 %s; virtual void v0(); inline void cl(); De(); };\n'%(mi,', '.join(sorted(fl)))+de%' '.join('%s = 0;'%x for x in fl))
 K(a,'De','v',*P)
if __name__=='__main__': main()
