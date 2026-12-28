import os,itertools,swd,bat,re
from multiprocessing.pool import ThreadPool
S=os.environ['S']; T=bat.target('00c238b0'); J=[]
H=open(S+'/gm/u2_00c23a2c.cpp').read().replace('u32 k, a[28];','u32 k, a;').replace('00c23a2c','00c238b0').split('// as')[0]
D2='E* p = &a[n]; E* q = &a[n - 1]; for (int j = n - 1; j >= i; --j) {'
print(D2 in H)
D=[D2,'E* q = &a[n - 1]; E* p = &a[n]; for (int j = n - 1; j >= i; --j) {','E* p = &a[n]; E* q = p - 1; for (int j = n - 1; j >= i; --j) {','E* p = &a[n]; int j = n - 1; E* q = &a[j]; for (; j >= i; --j) {','E* p = a + n; E* q = a + n - 1; for (int j = n - 1; j >= i; --j) {','int j = n - 1; E* p = &a[j + 1]; E* q = &a[j]; for (; j >= i; --j) {','int j = n - 1; E* p = &a[n]; E* q = &a[j]; for (; j >= i; --j) {','E* p = &a[n]; for (int j = n - 1; j >= i; --j) { E* q = &a[j];','E* p = &a[n]; E* q = &a[n - 1]; for (int j = n - 1; !(j < i); --j) {','E* p = &a[n]; E* q = &a[n - 1]; for (int j = n - 1; i <= j; --j) {']
ST=[('u32 k, a;',''),('u32 k; float a;',''),('u32 k; void* a;','')]
M=[('--n; bool z','--n; bool z'),('--n; bool z','bool z = 0; --n; bool z_'),('--n; bool z','n--; bool z')]
SW=['E t; __builtin_memcpy(&t, &x, sizeof(E)); __builtin_memcpy(&x, &y, sizeof(E)); __builtin_memcpy(&y, &t, sizeof(E));','E t = x; x = y; y = t;']
for d in range(len(D)):
  for s in range(3):
    for sw in range(2):
      for a in range(4):
        for ty in ('int','u32'):
          x=H.replace(D2,D[d]).replace('u32 k, a;',ST[s][0]).replace(SW[0],SW[sw])
          if a==1: x=x.replace('if (!a || !n) return 0;','if (a == 0) return 0; if (n == 0) return 0;')
          if a==2: x=x.replace('p = q; --q;','--p; --q;')
          if a==3: x=x.replace('p = q; --q;','p = q--;')
          if ty=='u32': x=x.replace('bool z = 0;','int z = 0;').replace('bool s = 0;','int s = 0;')
          J.append((x,(d,s,sw,a,ty)))
def g(t):
    k,(x,n)=t; q=swd.compf('fn_00c238b0',k,x,['-O2']); return (bat.sc(T,q[1]) if q!='x' else 9999,n,k)
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:6],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1])
for d in range(len(D)): print(d,[r[:2] for r in R if r[1][0]==d][:1])
open(S+'/c238.cpp','w').write(J[R[0][2]][0])
print('====='); J=[]
B=H.replace(D2,D[1]); print(B[B.index('extern'):])
DQ='E* q = &a[n - 1]; E* p = &a[n]; int j = n - 1; for (; j >= i; --j) {'
B=B.replace(D[1],DQ)
iv=[('for (int i = 0; ; ++i) {',''),('int i = 0; for (; ; ++i) {',''),('int i, j; for (i = 0; ; ++i) {','j'),('int j, i; for (i = 0; ; ++i) {','j'),('int j; for (int i = 0; ; ++i) {','j'),('int j; int i = 0; while (1) {','jw'),('int i = 0; while (1) {','w'),('int i = 0; do {','d')]
for ii,(a,f) in enumerate(iv):
  for m in range(8):
    for ex in range(4):
      for wh in range(3):
        x=B.replace('for (int i = 0; ; ++i) {',a)
        if 'j' in f: x=x.replace('int j =','j =')
        if 'w' in f: x=x.replace('if (!z) break; }','if (!z) break; ++i; }')
        if 'd' in f: x=x.replace('if (!z) break; }','if (!z) break; ++i; } while (1);')
        if m&1: x=x.replace('--n; bool z = 0; {','bool z = 0; --n; {')
        if m&2: x=x.replace('E* q = &a[n - 1]; E* p = &a[n]; int j = n - 1;','int j = n - 1; E* q = &a[n - 1]; E* p = &a[n];') if 'j' not in f else x.replace('E* q = &a[n - 1]; E* p = &a[n]; j = n - 1;','j = n - 1; E* q = &a[n - 1]; E* p = &a[n];')
        if m&4: x=x.replace('--n; ','n = n - 1; ')
        if ex&1: x=x.replace('int j = i + 1','int j = 1 + i').replace(' j = i + 1',' j = 1 + i')
        if ex&2: x=x.replace('j <= n; ++j','!(n < j); ++j')
        if wh==1: x=x.replace('for (; j >= i; --j) {','while (j >= i) { --j;')
        if wh==2: x=x.replace('for (; j >= i; --j) {','if (j >= i) do {').replace('p = q; --q; }','p = q; --q; } while (--j >= i);')
        J.append((x,(ii,m,ex,wh)))
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:4],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1])
open(S+'/c238.cpp','w').write(J[R[0][2]][0])
