import sys,re,itertools; sys.path.insert(0,'build/heron'); from nsc import *
from concurrent.futures import ThreadPoolExecutor
s=open('build/heron/uk/000e9090.cpp').read()
J=[]
FN=['if (r < 0 && r != -5) fn_000e6cdc(s->f, r); else s->e = 0;','int q = r; if (r < 0 && q != -5) fn_000e6cdc(s->f, q); else s->e = 0;','if (r < 0) { int q = r; if (q != -5) { fn_000e6cdc(s->f, q); return; } } s->e = 0;','if (r >= 0) goto o; { int q = r; if (q != -5) { fn_000e6cdc(s->f, q); return; } } o: s->e = 0;','if (bad(r)) fn_000e6cdc(s->f, r); else s->e = 0;','if (r >= 0 || r == -5) s->e = 0; else fn_000e6cdc(s->f, r);','if (s->e = r, r < 0 && r != -5) fn_000e6cdc(s->f, r); else s->e = 0;']
for rt in ('int','s64','u32'):
 for pt in ('int','s64','u32'):
  for f in FN:
   for m in ('fin(s, run(s));','int r = run(s); fin(s, r);','int r; fin(s, r = run(s));'):
    for h in ('int r = s->e;','const int& r = s->e;','s64 r = s->e;'):
     z=s.replace('static inline int run','static inline %s run'%rt).replace('static inline void fin(S* s, int r) { if (r < 0 && r != -5) fn_000e6cdc(s->f, r); else s->e = 0; }','').replace('extern "C" void fn_000e9090(S* s) { fin(s, run(s)); }','static inline void fin(S* s, %s r) { %s }\nextern "C" void fn_000e9090(S* s) { %s }'%(pt,f,m)).replace('int r = s->e;',h)
     J.append(((rt,pt,f,m,h),z))
print(len(J))
best=99999999
with ThreadPoolExecutor(3) as ex:
  for (k,z),v in zip(J,ex.map(lambda j:ns(j[1]),J)):
    if v<best: best=v; print(v,k,flush=True); open('/tmp/claude-0/s/9090b.cpp','w').write(z)
