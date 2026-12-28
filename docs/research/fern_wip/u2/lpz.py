import sys; sys.argv=['x','1']
from ini3 import *
VTI['00c030bc']=[fr.REF.replace('typedef Ref<1>','typedef Ref<2>')]
J=[]
Bd=['e->key = 0; e->value = none; e->next = 0; e->at = 0;','reset(e);','e->wipe(none);','reset2(e);','e[0].key = 0; e[0].value = none; e[0].next = 0; e[0].at = 0;']
for ini in ('cache_entry* base = block->base; ',''):
  for bd in Bd:
    for ex in ('cache_entry* e = &B[i];','cache_entry* e = B + i;','cache_entry& r = B[i]; cache_entry* e = &r;','cache_entry* e = i + B;','cache_entry* e = i + 1 != 0 ? &B[i] : 0;','cache_entry* e = entry_of(B, i + 1);','cache_entry* e = &B[i + 1]; e--;','cache_entry* e = (cache_entry*)((u32)B + i * sizeof(cache_entry));','const u32 k = i; cache_entry* e = &B[k];','u16 k = i; cache_entry* e = &B[k];'):
      for l in ('for (T i = 0; i < size; i++) { @ }','T i = 0; while (i < size) { @ i++; }'):
        for t in ('u32','int','u16'): J.append((ini+l.replace('T i',t+' i').replace('@',ex+' '+bd)).replace('B[','%s['%('base' if ini else 'block->base')).replace('B +','%s +'%('base' if ini else 'block->base')).replace('+ B','+ %s'%('base' if ini else 'block->base')).replace('(B','(%s'%('base' if ini else 'block->base')).replace('u32)B','u32)%s'%('base' if ini else 'block->base')))
HEADX=HEAD
import ini3
ini3.HEAD=HEAD.replace('    void clear() {','    static cache_entry* entry_of(cache_entry* b, u16 i) { return i != 0 ? &b[i - 1] : 0; }\n    void clear() {')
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
