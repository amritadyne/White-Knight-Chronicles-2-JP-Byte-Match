import itertools,re,os; S=os.environ['S']; import fl
H='''#include "wkc2.h"
struct St; struct Ob { int a; u32 b; int c; s8 d; };
extern "C" { int fn_00a4163c(St*, int*); int fn_00a4176c(St*, u32*); int fn_00a4189c(St*, s8*); }
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
'''
A,B,C,D='fn_00a4163c(s, &o->a)','fn_00a4176c(s, &o->b)','fn_00a4163c(s, &o->c)','fn_00a4189c(s, &o->d)'
V=[]
import itertools
X=(A,B,C,D)
F={'g':'if (%s == 0) goto e; if (%s == 0) goto e;','r':'if (%s == 0) return -21; if (%s == 0) return -21;'}
def two(k,x,y,z): # returns statement, on fail
  return {'and':'if (!(%s && %s)) %s','or':'if (%s == 0 || %s == 0) %s','or2':'if (!%s || !%s) %s','bit':'if ((%s == 0) | (%s == 0)) %s','sep':'if (%s == 0) Z if (%s == 0) %s'.replace('Z',z)}[k]%(x,y,z)
for a in ('and','or','or2','sep'):
 for b in ('and','or','or2','sep'):
  for z1 in ('goto e;','return -21;'):
   for z2 in ('goto e;','return -21;'):
    V.append('int f(St* s, Ob* o) { %s %s return 0; e: return -21; }'%(two(a,A,B,z1),two(b,C,D,z2)))
    V.append('int f(St* s, Ob* o) { int r = 0; %s %s return r; e: r = -21; return r; }'%(two(a,A,B,z1.replace('return -21;','{ r = -21; return r; }')),two(b,C,D,z2.replace('return -21;','{ r = -21; return r; }'))))
    V.append('static inline bool g(St* s, Ob* o) { %s return true; }\nint f(St* s, Ob* o) { if (!g(s, o)) %s %s return 0; e: return -21; }'%(two(a,A,B,'return false;'),z1,two(b,C,D,z2)))
    V.append('static inline bool g(St* s, Ob* o) { %s return true; }\nint f(St* s, Ob* o) { %s if (!g(s, o)) %s return 0; e: return -21; }'%(two(a,C,D,'return false;'),two(b,A,B,z1),z2))
    V.append('static inline int g(St* s, Ob* o) { %s return 0; }\nint f(St* s, Ob* o) { %s return g(s, o); e: return -21; }'%(two(a,C,D,'return -21;'),two(b,A,B,z1)))
for p in itertools.product((A+' == 0','!'+A),(B+' == 0','!'+B),('goto e;','return -21;')):
  V.append('int f(St* s, Ob* o) { do { if (%s) break; if (%s) break; if (%s == 0) break; if (%s == 0) break; return 0; } while (0); return -21; }'%(p[0],p[1],C,D))
  V.append('int f(St* s, Ob* o) { do { if (%s) break; if (%s) break; if (%s == 0) %s if (%s == 0) %s return 0; } while (0); e: return -21; }'%(p[0],p[1],C,p[2],D,p[2]))
V=[H+v+'\n// as ._Z1fP2StP2Ob 00a5dabc\n' for v in V]
fl.fl('00a5dabc',V)
