import os,sys; S=os.environ['S']; sys.path.insert(0,S); from dual_c import comp
F={}
for gt in ('int','unsigned','long','E1'):
  for i,b in enumerate(('int r = g(1); *st |= r;','int r = g(1); *st = r | *st;','unsigned r = g(1); *st |= r;','int r; r = g(1); *st = *st | r;','int r = g(1); int o = *st; *st = o | r;','int r = 0; r |= g(1); *st |= r;','int r = 0; r = g(1); *st = *st + r - (*st & r);','int r = 0; if (st) r = g(1); *st |= r;','long r = g(1); *st |= r;','unsigned long r = g(1); *st = (int)((unsigned long)*st | r);','int r = (int)g(1); int& s = *st; s = s | r;','int r[1]; r[0] = g(1); *st |= r[0];','volatile int* s = st; int r = g(1); *s |= r;','*st = g(1) | *st;','*st = (int)((unsigned)g(1) | (unsigned)*st);')):
    F[gt+str(i)]=('enum E1{A1,B1=65536}; %s g(int);'%gt,b)
for k,(d,b) in F.items():
  R=[]
  for tail in ('','cmp'):
    s='#include "wkc2.h"\n%s\nint fn_t(int* st) { %s %s }\n'%(d,b,'if (*st != 0) return 5; return 7;' if tail else 'return 9;')
    try: o=comp('_Z4fn_tPi',s,['-O2']); R+=[x for x in o if x.startswith('or ')]
    except Exception as e: R+=['err']
  print(k,R)
