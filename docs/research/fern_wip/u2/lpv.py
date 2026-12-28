import sys; sys.argv=['x','1']
from ini3 import *
VTI['00c030bc']=[fr.REF.replace('typedef Ref<1>','typedef Ref<2>')]
J=[]
Bd=['e->key = 0; e->value = none; e->next = 0; e->at = 0;','reset(e);','e->key = 0; e->value = none; e->at = 0; e->next = 0;']
for ini in ('cache_entry* base = block->base; ','cache_entry* b0 = block->base; cache_entry* base = b0; ','cache_entry* const& b0 = block->base; cache_entry* base = b0; ','cache_entry* base = block->base + 0; ','cache_entry* b0 = block->base; cache_entry* base = &b0[0]; ','cache_entry* b0 = block->base; cache_entry* z = b0 + size; cache_entry* base = b0; '):
  for bd in Bd:
    for l in ('for (T i = 0; i < size; i++, base++) { cache_entry* e = base; @ }','for (T i = 0; i < size; i++) { cache_entry* e = base; @ ++base; }','for (T i = 0; i < size; i++) { cache_entry* e = base; base++; @ }','for (T i = 0; i < size; i++) { cache_entry* e = base++; @ }','for (T i = 0; i < size; i++) { cache_entry* e = base; @ base = e + 1; }','for (T i = 0; i < size; i++) { cache_entry* e = base; @ e++; base = e; }','cache_entry* e = base; for (T i = 0; i < size; i++) { @ e = e + 1; }','cache_entry* e = base; T i = 0; while (true) { if (i >= size) break; @ i++; e++; }','for (T i = 0; i < size; i++) { cache_entry* e = base + i; @ }','T i = 0; goto t; l: base++; { cache_entry* e = base; @ } i++; t: if (i < size) goto l;','T i = 0; if (size > 0) { l: { cache_entry* e = base; @ } i++; if (i < size) { base++; goto l; } }','T i = 0; if (size > 0) while (1) { { cache_entry* e = base; @ } i++; if (i >= size) break; base++; }'):
      for t in ('u32','int'): J.append(ini+l.replace('T i',t+' i').replace('@',bd))
W=[]
BD='e->key = 0; e->value = none; e->next = 0; e->at = 0;'
for v,w in (('e->value = none;','e->value.operator=(none);'),('e->value = none;','resource_ref* r = &e->value; *r = none;'),('e->value = none;','setv(e, none);'),('e->value = none;','setw(e);'),('e->key = 0;','e->key = 0;')):
  W.append(BD.replace(v,w))
W+=['reset(e);','{ cache_entry* q = e; '+BD.replace('e->','q->')+' }','seta(e); e->next = 0; e->at = 0;','seta(e); setb(e);','e->key = 0; e->value = none; setb(e);','(*e).wipe(none);','seta2(*e); e->next = 0; e->at = 0;','e->key = 0; e->value = none; u16 z = 0; e->next = z; e->at = z;']
J=[]
W=[BD,'reset(e);','e->wipe(none);']
for w in W:
  for t in ('u32','int'):
    for a in ('u32 b = (u32)block->base; cache_entry* e = (cache_entry*)b;','void* b = block->base; cache_entry* e = (cache_entry*)b;','char* b = (char*)block->base; cache_entry* e = (cache_entry*)b;','int b = (int)block->base; cache_entry* e = (cache_entry*)b;','const cache_entry* b = block->base; cache_entry* e = (cache_entry*)b;','cache_entry* const b = block->base; cache_entry* e = b;','cache_block* k = block; cache_entry* e = k->base;','cache_entry* const& b = block->base; cache_entry* e = b;','volatile cache_entry* b = block->base; cache_entry* e = (cache_entry*)b;','cache_entry* b = block->base; cache_entry* z = b; cache_entry* e = z;'):
      for l in ('for (T i = 0; i < size; i++, e++) { @ }','for (T i = 0; i < size; i++) { @ e++; }'): J.append(a+' '+l.replace('T i',t+' i').replace('@',w))
    for a in ('u32 p = (u32)block->base;','int p = (int)block->base;'):
      for l in ('for (T i = 0; i < size; i++, p += sizeof(cache_entry)) { cache_entry* e = (cache_entry*)p; @ }','for (T i = 0; i < size; i++) { cache_entry* e = (cache_entry*)p; p += sizeof(cache_entry); @ }'): J.append(a+' '+l.replace('T i',t+' i').replace('@',w))
    for a in ('char* p = (char*)block->base;','void* v = block->base; char* p = (char*)v;'):
      for l in ('for (T i = 0; i < size; i++, p += sizeof(cache_entry)) { cache_entry* e = (cache_entry*)p; @ }','for (T i = 0; i < size; i++) { cache_entry* e = (cache_entry*)p; @ p += sizeof(cache_entry); }'): J.append(a+' '+l.replace('T i',t+' i').replace('@',w))
import ini3
ini3.HEAD=HEAD.replace('    void clear() {','    void setw(cache_entry* e) { e->value = none; } void seta(cache_entry* e) { e->key = 0; e->value = none; } void seta2(cache_entry& e) { e.key = 0; e.value = none; } static void setb(cache_entry* e) { e->next = 0; e->at = 0; } static void setv(cache_entry* e, const resource_ref& n) { e->value = n; }\n    void clear() {')
AXI['lp']=J; T={a:bat.target(a) for a in ('00bffb5c',)}
k0=ast.literal_eval(open(S+'/b5_00bffb5c.txt').readline())
def g(z):
    n,(a,q)=z; k=list(k0); k[KN.index('lp')]=q; k[-1]=0; s=mkI(a)(k); r=compf('fn_'+a,n,s,['-O2'])
    
    if isinstance(r,str): return (9999,a,q,ERR[-1][-100:])
    o=r[1][48:112]; return (bat.sc(T[a],r[1]),a,J[q],sum(x.startswith('mr ') and x.endswith(',r9') for x in o[:12]),any(o[z].startswith('bgt') and 'addi' in o[z+1] for z in range(35,63)), any(o[z]=='b ' or o[z].startswith('b >') for z in range(14)))
from swd import ERR
with ThreadPoolExecutor(4) as ex: R=sorted(ex.map(g,enumerate((a,q) for a in T for q in range(len(J)))),key=lambda r:r[0])
for a in T: [print(*r) for r in [r for r in R if r[1]==a][:8]]
for a in T:
    M_={}
    for r in R:
        if len(r)>5: M_.setdefault((r[0],r[3],r[5]),[]).append(r[2])
    for q in sorted(M_)[:14]: print(q,len(M_[q]),M_[q][0][:230])
    r=[r for r in R if r[1]==a][0]; k=list(k0); k[KN.index('lp')]=J.index(r[2]); k[-1]=0; open(S+'/lpx_%s.cpp'%a,'w').write(mkI(a)(k))
