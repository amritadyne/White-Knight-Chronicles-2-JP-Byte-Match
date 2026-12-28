import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00c6ab68'; J=[]
for o in (20,):
 for h in ('wkc2_xstring.h','wkc2_gstring.h'):
  for d in ('','#define GS_TIDY_CALL\n'):
   for t in ('Ss','Bs<char>'):
    J.append(('#include "wkc2.h"\n%s#include "%s"\nstruct S_X { char p[%d]; const char* m; };\nextern "C" %s fn_X(const S_X* s) { return %s(s->m); }\n'.replace('X',a)%(d,h,o,t,t),(h,d,t)))
for f in (['-O2'],['-O3'],HF): R=run(a,'fn_'+a,J,f)
