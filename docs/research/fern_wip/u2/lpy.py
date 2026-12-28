import sys; sys.argv=['x','1']
from ini3 import *
VTI['00c030bc']=[fr.REF.replace('typedef Ref<1>','typedef Ref<2>')]
J=[]
Bd=['e->key = 0; e->value = none; e->next = 0; e->at = 0;','reset(e);','e->key = 0; e->value = none; e->at = 0; e->next = 0;']
for ini in ('cache_entry* base = block->base; ','cache_entry* b0 = block->base; cache_entry* base = b0; ','cache_entry* const& b0 = block->base; cache_entry* base = b0; ','cache_entry* base = block->base + 0; ','cache_entry* b0 = block->base; cache_entry* base = &b0[0]; ','cache_entry* b0 = block->base; cache_entry* z = b0 + size; cache_entry* base = b0; '):
  for bd in Bd:
    for l in ('for (T i = 0; i < size; i++, base++) { cache_entry* e = base; @ }','for (T i = 0; i < size; i++) { cache_entry* e = base; @ ++base; }','for (T i = 0; i < size; i++) { cache_entry* e = base; base++; @ }','for (T i = 0; i < size; i++) { cache_entry* e = base++; @ }','for (T i = 0; i < size; i++) { cache_entry* e = base; @ base = e + 1; }','for (T i = 0; i < size; i++) { cache_entry* e = base; @ e++; base = e; }','cache_entry* e = base; for (T i = 0; i < size; i++) { @ e = e + 1; }','cache_entry* e = base; T i = 0; while (true) { if (i >= size) break; @ i++; e++; }','for (T i = 0; i < size; i++) { cache_entry* e = base + i; @ }','T i = 0; goto t; l: base++; { cache_entry* e = base; @ } i++; t: if (i < size) goto l;','T i = 0; if (size > 0) { l: { cache_entry* e = base; @ } i++; if (i < size) { base++; goto l; } }','T i = 0; if (size > 0) while (1) { { cache_entry* e = base; @ } i++; if (i >= size) break; base++; }'):
      for t in ('u32','int'): J.append(ini+l.replace('T i',t+' i').replace('@',bd))
AXI['lp']=J; T={a:bat.target(a) for a in ('00bffb5c',)}
k0=ast.literal_eval(open(S+'/b5_00bffb5c.txt').readline())
def g(z):
    n,(a,q)=z; k=list(k0); k[KN.index('lp')]=q; k[-1]=0; s=mkI(a)(k); r=compf('fn_'+a,n,s,['-O2'])
    return (9999,a,q,ERR[-1][-100:]) if isinstance(r,str) else (bat.sc(T[a],r[1]),a,J[q])
from swd import ERR
with ThreadPoolExecutor(4) as ex: R=sorted(ex.map(g,enumerate((a,q) for a in T for q in range(len(J)))),key=lambda r:r[0])
for a in T: [print(*r) for r in [r for r in R if r[1]==a][:8]]
for a in T:
    r=[r for r in R if r[1]==a][0]; k=list(k0); k[KN.index('lp')]=J.index(r[2]); k[-1]=0; open(S+'/lpx_%s.cpp'%a,'w').write(mkI(a)(k))
