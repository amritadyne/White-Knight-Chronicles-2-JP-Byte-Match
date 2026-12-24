import mq6; from mq6 import hd,Q3,FI,h
from mab import *
F.clear()
from mam import main
import itertools as it
C5='struct Cw { bool b; int c[2]; ~Cw() { if (b) { fn_0105af48(c); b = false; } } };\n'
P=[]
# variants of mutex/sem fini
for mf in ('if (b) { fn_0105b1c8(this); b = false; }','if (b) { fn_0105b1c8(this); ini(); }','fin(); ini();','if (b) { bool z = false; fn_0105b1c8(this); b = z; }','bool z = false; if (b) { fn_0105b1c8(this); b = z; }'):
 e='void ini() { b = false; } '
 M='struct My { u64 x[3]; bool b; %s~My() { %s } };\n'%(e if 'fin()' not in mf else e+'void fin() { if (b) fn_0105b1c8(this); } ',mf)
 S_='struct Sy { u32 h; bool b; %s~Sy() { %s } };\n'%(e if 'fin()' not in mf else e+'void fin() { if (b) sc3(h, 91); } ',mf.replace('fn_0105b1c8(this)','sc3(h, 91)'))
 for q in ('My m; My m2;','My m[2];'):
  P.append(('38640',h.replace('typedef unsigned long long u64;',FI+'typedef unsigned long long u64;',1)+M+C5+'struct Q { int a, b, c, d; %s Cw c1; int cnt; };\nvoid f(Q* q) { q->~Q(); }'%q))
 for base in (0,1):
  B='struct Bl { Sy s; My m; };\n'
  for o in (('a = 0; b = 0;','b = 0; a = 0;')):
   P.append(('386f0',h.replace('typedef unsigned long long u64;',FI+'typedef unsigned long long u64;',1)+M+S_+('struct T { int a, b, c; My m; Sy s; ~T() { %s } };\nvoid f(T* q) { q->~T(); }'%o if 0 else ('struct T { int a, b, c; Sy s; My m; ~T() { %s } };\nvoid f(T* t) { t->~T(); }'%o if base==0 else 'struct Ba { int a, b, c; void clr() { %s } }; struct T : Ba { Sy s; My m; void fi() { clr(); s.~Sy(); m.~My(); } };\nvoid f(T* t) { t->fi(); }'%o))))
  for o in it.permutations(('a = 0;','b = 0;','c = 0;')):
   o=' '.join(o)
   P.append(('38774',h.replace('typedef unsigned long long u64;',FI+'typedef unsigned long long u64;',1)+M+S_+('struct T { int a, b, c; Sy s; My m; ~T() { %s } };\nvoid f(T* t) { t->~T(); }'%o if base==0 else 'struct Ba { int a, b, c; void clr() { %s } }; struct T : Ba { Sy s; My m; void fi() { clr(); m.~My(); s.~Sy(); } };\nvoid f(T* t) { t->fi(); }'%o)))
C('00b38640','P1Q',*[s for k,s in P if k=='38640'])
C('00b386f0','P1T',*[s for k,s in P if k=='386f0'])
C('00b38774','P1T',*[s for k,s in P if k=='38774'])
if __name__=='__main__': main()
