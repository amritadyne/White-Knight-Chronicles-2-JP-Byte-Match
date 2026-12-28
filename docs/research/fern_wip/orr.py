import os,sys; S=os.environ['S']; sys.path.insert(0,S); from dual_c import comp
F={'plain':('int g(int);','*st |= g(1);'),'u32':('unsigned g(int);','*st |= g(1);'),'long':('long g(int);','*st |= g(1);'),'enum':('enum Z{A,B=65536}; Z g(int);','*st |= g(1);'),
'ulong':('unsigned long g(int);','*st |= g(1);'),'char':('unsigned char g(int);','*st |= g(1);'),'short':('short g(int);','*st |= g(1);'),
'ref':('const int& g(int);','*st |= g(1);'),'thr':('int g(int) throw();','*st |= g(1);'),'wrap':('int h(int); static inline int g(int x) { return h(x); }','*st |= g(1);'),
'orfn':('int g(int); static inline int& oo(int& a, int b) { return a |= b; }','oo(*st, g(1));'),'orfnc':('int g(int); static inline int& oo(int& a, const int& b) { return a |= b; }','oo(*st, g(1));'),
'orfn3':('int g(int); static inline int oo(int a, int b) { return a | b; }','{ int r = g(1); *st = oo(*st, r); }'),'eorr':('enum Z{A,B=65536}; Z g(int);','*st = (int)((Z)*st | g(1));'),'long2':('long g(int);','*(long*)st |= g(1);')}
for k,(d,b) in F.items():
  for tail in ('','cmp'):
    s='#include "wkc2.h"\n%s\nint fn_t(int* st) { %s %s }\n'%(d,b,'if (*st != 0) return 5; return 7;' if tail else 'return 9;')
    o=comp('_Z4fn_tPi',s,['-O2']); print(k,tail,[x for x in o if x.startswith('or ')])
