from alt import *
import itertools,bat
s=open(S+'/keep/hz_00b02e4c.cpp').read(); V=[s]
cl=re.search(r' put\(q, (.*?)\);',s[s.index('\nvoid f('):])
for perm in itertools.permutations('cdab'):
 for vm in range(16):
  for w in (0,1):
   L=''
   for i,o in enumerate(perm):
     t='u16' if o in 'cd' else 'u32'
     L+='%s k%s = %s; '%('int' if w and t=='u16' else t,o,'*(volatile %s*)&k.%s'%(t,o) if vm>>i&1 else 'k.'+o)
   V.append(s.replace(cl[0],' '+L+'q->d = kd; q->b = kb; q->a = ka; q->c = kc;'))
b=(99,None)
for i in range(0,len(V),100):
  r,D=bat.score('00b02e4c',V[i:i+100],fl=['-O2']); k=r.index(min(r))
  if r[k]<b[0]: b=(r[k],V[i+k]); DD=D[k]
print(b[0]); bat.show('00b02e4c',DD,800)
if b[0]<12: open(S+('/keep/hz_00b02e4c.cpp' if b[0] else '/gm/u2_00b02e4c.cpp'),'w').write(b[1])
