from shp import *
z=open(S+'/dl_ffi/dl.c').read(); k='void* fn_00b9e8e8('; i=z.index(k)
i=z.rindex('\n',0,i)+1
V=[z[:i]+''.join('extern int d%d;'%q for q in range(n))+'\n'+z[i:] for n in range(0,40)]
T=bat.target('00b9e8e8')
with ThreadPoolExecutor(4) as p: R=dict(p.map(comp1,enumerate(V)))
import collections; D=collections.defaultdict(list)
for i in range(len(V)):
    O=bat.norm(bat.parse('\n'.join(R[i]['.fn_00b9e8e8']))); D[bat.sc(T,O)].append(i)
print(sorted(D.items()))
