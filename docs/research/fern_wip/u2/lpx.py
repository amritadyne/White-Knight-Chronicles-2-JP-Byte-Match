import sys; sys.argv=['x','1']
from ini3 import *
VTI['00c030bc']=[fr.REF.replace('typedef Ref<1>','typedef Ref<2>')]
def forms(ty):
    B='cache_entry* base = block->base; '
    L=['for (%s i = 0; i < size; i++) { cache_entry* e = base + i; %s }','for (%s i = 0; i < size; i++) { cache_entry* e = base; %s base++; }','for (%s i = 0; i < size; ++i, ++base) { cache_entry* e = base; %s }','for (%s i = 0; i < size; i++) { cache_entry* e = base++; %s }','for (%s i = 0; i < size; i++) { cache_entry* e = &block->base[i]; %s }','%s i = 0; while (i < size) { cache_entry* e = base + i; i++; %s }','%s i = 0; if (size != 0) do { cache_entry* e = base++; %s } while (++i < size);','for (%s i = 0; i < size; i++) { cache_entry& q = base[i]; cache_entry* e = &q; %s }','%s i = 0; for (;;) { if (i >= size) break; cache_entry* e = base; %s i++; base++; }','%s i = 0; if (i < size) for (;;) { cache_entry* e = base; %s i++; if (i >= size) break; base++; }','%s i = 0; for (;;) { if (i >= size) break; cache_entry* e = base; %s base++; i++; }','for (%s i = 0; i < size; i++) { cache_entry* e = (cache_entry*)((char*)base + i * sizeof(cache_entry)); %s }']
    return [B+l%(ty,b) for l in L for b in ('reset(e);','e->wipe(none);','reset1(e);','e->key = 0; e->value = none; e->next = 0; e->at = 0;','e->key = 0; e->value = none; e->at = 0; e->next = 0;')]
J=[l for t in ('u32','int','u16') for l in forms(t)]
AXI['lp']=J; T={a:bat.target(a) for a in ('00bffb5c','00c030bc')}
k0=ast.literal_eval(open(S+'/b5_00bffb5c.txt').readline())
def g(z):
    n,(a,q)=z; k=list(k0); k[KN.index('lp')]=q; k[-1]=0; s=mkI(a)(k); r=compf('fn_'+a,n,s,['-O2'])
    return (9999,a,q,ERR[-1][-100:]) if isinstance(r,str) else (bat.sc(T[a],r[1]),a,J[q])
from swd import ERR
with ThreadPoolExecutor(4) as ex: R=sorted(ex.map(g,enumerate((a,q) for a in T for q in range(len(J)))),key=lambda r:r[0])
for a in T: [print(*r) for r in [r for r in R if r[1]==a][:4]]
for a in T:
    r=[r for r in R if r[1]==a][0]; k=list(k0); k[KN.index('lp')]=J.index(r[2]); k[-1]=0; open(S+'/lpx_%s.cpp'%a,'w').write(mkI(a)(k))
