import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
J=[]
for b in ('if (r != n) f = 0; return f;','if (r == n) return f; return 0;','return r == n ? f : 0;','if (r != n) return 0; return f;','return r != n ? 0 : f;'):
  for t in ('int f','u32 f','char* f','long long f'):
    for nn in ('int','u32','char*'):
      for rt in ('int','u32'):
        J.append(('#include "wkc2.h"\nextern "C" int fn_00b90a28(int, int, u32, int);\nextern "C" int fn_00b9901c(FF, int p, int n) { int r = fn_00b90a28(p, 1, (u32)n, (int)f); BB }\n'.replace('int r =',rt+' r =').replace('FF',t).replace('BB',b.replace('return f','return (int)f').replace('? f','? (int)f').replace(': f',': (int)f')),(b,t,rt)))
R=run('00b9901c','fn_00b9901c',J,['-O2']); 
if R[0][0]==0:
  for a in ('00b9901c','00b98f34','00b98c88','00b98b88'): keep(a,'fn_'+a,'u2',R,[(J[R[0][2]][0].replace('00b9901c',a),0)]*len(J))
x=open(S+'/gm/u2_00ae93b0.cpp').read()
for s in ('D1','D2'): print(run('00ae9428','_ZN10T_00ae93b0%sEv'%s,[(x,0)],['-O2'])[:1])
J=[]
for w in ('u16','wchar_t','short'):
 for c in ('(d > s && d < s + n)','(s < d && d < s + n)','(s < d && s + n > d)'):
  for l1 in ('d2 += n; const T* q = s + n; while (n--) *--d2 = *--q;','for (u32 i = n; i != 0; i--) d[i - 1] = s[i - 1];','while (n) { --n; d[n] = s[n]; }','const T* q = s + n; d2 += n; for (; n; n--) *--d2 = *--q;','T* e = d + n; const T* q = s + n; for (; n; n--) *--e = *--q;'):
   for l2 in ('while (n--) *d2++ = *s++;','for (; n; n--) *d2++ = *s++;'):
    J.append(('#include "wkc2.h"\ntypedef %s T; extern "C" T* fn_00bbfff0(T* d, const T* s, u32 n) { T* d2 = d; if %s { %s } else { %s } return d; }\n'%(w,c,l1,l2),(w,c,l1,l2)))
R=run('00bbfff0','fn_00bbfff0',J,['-O2']); keep('00bbfff0','fn_00bbfff0','u2',R,J)
