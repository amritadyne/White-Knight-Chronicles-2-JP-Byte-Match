# rlf.py ADDR FILE FN: forms of the clearing loop in release() and reset()
import sys; B7=sys.argv[1:]; sys.argv=['x','1']
import itertools; from swd import *
a=B7[0]; s=open(B7[1]).read(); T=bat.target(a); fn=B7[2] if len(B7)>2 else '00bd4e7c'
b='cache_entry* base = block->base;\n                for (u32 i = 0; i < size; i++) reset(base++);'; assert b in s
RL=[b]+['cache_entry* base = block->base; '+x for x in ('for (u32 i = 0; i < size; i++) { reset(base); base++; }','for (u32 i = 0; i < size; i++) reset(&base[i]);','for (u32 i = 0; i < size; i++, base++) reset(base);','for (int i = 0; i < size; i++) reset(&base[i]);','for (int i = 0; i < size; i++) reset(base++);','for (int i = 0; i < size; i++, base++) reset(base);','for (u32 i = 0; i < size; i++) { cache_entry* e = base + i; reset(e); }','for (u32 i = 0; i < size; i++) { cache_entry* e = base++; reset(e); }','u32 i = 0; while (i < size) { reset(base++); i++; }','clear_n(base, size);','for (u32 i = 0; i < size; i++) base[i].wipe(none);','for (u32 i = 0; i < size; i++) (base++)->wipe(none);','for (u32 i = 0; i < size; i++, base++) base->wipe(none);')]+['for (u32 i = 0; i < size; i++) reset(&block->base[i]);','for (u32 i = 0; i < size; i++) reset(block->base + i);']
r0='void reset(cache_entry* e) { e->key = 0; e->value = none; e->next = 0; e->at = 0; }'; assert r0 in s
P4=[' '.join(p) for p in itertools.permutations(('e->key = 0;','e->value = none;','e->next = 0;','e->at = 0;'))]
RS=['void reset(cache_entry* e) { %s }'%p for p in P4]
import random; rnd=random.Random(1); J=[(x,r0) for x in RL]+[(x,y) for x in RL for y in RS[::3]]+[(b,y) for y in RS]
def g(z):
    n,(x,y)=z; t=s.replace(b,x).replace(r0,y+('\n    void clear_n(cache_entry* p, u32 n) { for (u32 i = 0; i < n; i++) reset(p++); }' if 'clear_n' in x else ''))
    i=t.index('struct cache_entry {'); j=t.index('};',i); t=t[:j]+' void wipe(const resource_ref& none) { cache_entry* e = this; %s }\n'%y[y.index('{')+1:y.rindex('}')]+t[j:]
    r=compf(fn,n,t,['-O2'])
    if isinstance(r,str): return 9999,ERR[-1][-200:]
    d=bat.sc(T,r[1]); open(S+'/rl_%s_%d.cpp'%(a,n),'w').write(t) if d==0 else 0; return d,len(r[1]),x[-60:],y
with ThreadPoolExecutor(4) as ex: R=sorted(ex.map(g,enumerate(J)),key=lambda z:z[0])
t=None; n=R[0]; import shutil
def again(x,y): 
    t=s.replace(b,x).replace(r0,y); i=t.index('struct cache_entry {'); return t
BX=[z for z in enumerate(J)]
q=g((9999,next(z for z in J if z[0][-60:]==R[0][2] and z[1]==R[0][3] and 'wipe' not in z[0]))) if 'wipe' not in R[0][2] else 0
open(S+'/rlb_%s.cpp'%a,'w').write(again(*next(z for z in J if z[0][-60:]==R[0][2] and z[1]==R[0][3])))
print(a,len(T),len(J)); [print(*z) for z in R[:6]]
