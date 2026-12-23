import c7; from c7 import *
F.clear()
V={'O':('Op n, c, d;','{}'),'P':('void *n, *c, *d;',C1),'I':('int n, c, d;',C1),'U':('u32 n, c, d;',C1),'F':('struct Tz { void *n, *c, *d; Tz() : n(0), c(0), d(0) {} } tz;','{}'),'G':('struct Tz { int n, c, d; Tz() : n(0), c(0), d(0) {} } tz;','{}'),'H':('struct Tz { Op* p; Tz() : p(0) {} } n, c, d;','{}'),'J':('Ob *n, *c, *d;',C1),'K':('struct Tz { void *n, *c, *d; Tz() : n(0), c(0), d(0) {} ~Tz(); } tz;','{}'),'L':('Op n; Op c; Op d;',': d(), c() {}'),'M':('void* n; int c, d;',C1),'N':('float* n; int* c; Bf* d;',C1),'Q':('Op n, c; int d;',': d(0) {}'),'R':('Op n; int c, d;',': c(0), d(0) {}'),'S':('Op n; Op c; void* d;',': d(0) {}')}
for k,(m,c) in V.items():
  for e in ('Op','int'):
    A_('00b20814',k+e,b.replace(M,m+' Ar<%s> a32; Ar<%s> a44;'%(e,e)).replace(C1,c))
if __name__=='__main__': main()
