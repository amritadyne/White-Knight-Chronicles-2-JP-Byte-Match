from alt import *
import itertools,bat
s=open(S+'/keep/hz_00b02e4c.cpp').read(); a='q->d = k.d; q->b = k.b; q->a = k.a; q->c = k.c; q->z = 0; q->op = 2;'; assert a in s
V=[]
for order in itertools.permutations('cdab'):
  L=' '.join('%s k%s = k.%s;'%('u16' if o in 'cd' else 'u32',o,o) for o in order)
  V.append(s.replace(a,L+' q->d = kd; q->b = kb; q->a = ka; q->c = kc; q->z = 0; q->op = 2;'))
  L=L.replace('u16','int')
  V.append(s.replace(a,L+' q->d = kd; q->b = kb; q->a = ka; q->c = kc; q->z = 0; q->op = 2;'))
  L=' '.join('%s k%s = *(volatile %s*)&k.%s;'%(('u16' if o in 'cd' else 'u32',o)+('u16' if o in 'cd' else 'u32',o)) for o in order)
  V.append(s.replace(a,L+' q->d = kd; q->b = kb; q->a = ka; q->c = kc; q->z = 0; q->op = 2;'))
r,D=bat.score('00b02e4c',V,fl=['-O2']); o=sorted(zip(r,range(len(r)))); print(o[:12]); bat.show('00b02e4c',D[o[0][1]],800); 
if o[0][0]<14: open(S+('/keep/hz_00b02e4c.cpp' if o[0][0] else '/gm/u2_00b02e4c.cpp'),'w').write(V[o[0][1]])
