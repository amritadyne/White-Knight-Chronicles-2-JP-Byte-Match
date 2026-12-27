from pad import *
z=open(S+'/dl_ffi/dl_f.c').read(); i,j=cut(z,'00b9dac4')
gos('00b9dac4',[z[:j]],700)
F=comp1((9,z[:j]))[1]; O=bat.norm(bat.parse('\n'.join(F['.fn_00b9dac4']))); T=bat.target('00b9dac4')
for lo,hi in ((36,45),(74,82)): print(' | '.join(T[lo:hi]),'\n',' | '.join(O[lo:hi]))
import itertools
o=z[i:j]
V=[];N=[]
def add(n,x):
    assert x!=o or n=='base',n
    for q in (0,21,36,26): V.append(z[:i]+''.join('extern int d%d;'%k for k in range(q))+'\n'+x); N.append((n,q))
add('base',o)
add('next minus',o.replace('chunk_plus_offset(p, psize)','((mchunkptr)(((char*)p) + psize))'))
add('next rev',o.replace('mchunkptr next = chunk_plus_offset(p, psize)','mchunkptr next = (mchunkptr)(psize + (char*)p)'))
add('psize u32',o.replace('size_t psize = chunksize(p)','unsigned psize = chunksize(p)'))
add('prev direct',o.replace('mchunkptr prev = chunk_minus_offset(p, prevsize);\n            psize += prevsize;\n            p = prev;','mchunkptr prev = chunk_minus_offset(p, prevsize);\n            p = prev; psize += prevsize;'))
add('psize= sum',o.replace('            psize += prevsize;\n            p = prev;','            psize = prevsize + psize;\n            p = prev;'))
r=go('00b9dac4',V,0); print([(s,N[k]) for s,k in r])
