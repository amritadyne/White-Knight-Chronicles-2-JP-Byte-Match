from alt import *
import itertools,bat
s=open(S+'/keep/hz_00b02e4c.cpp').read(); V=[s]
m=re.search(r'static inline void put\(.*',s)[0]; cl=re.search(r' put\(q, (.*?)\);',s[s.index('\nvoid f('):])
for perm in itertools.permutations('cdab'):
  L=''.join('%s k%s = *(volatile %s*)&k.%s; '%(('u16' if o in 'cd' else 'u32',o)+('u16' if o in 'cd' else 'u32',o)) for o in perm)
  V.append(s.replace(cl[0],' '+L+'q->d = kd; q->b = kb; q->a = ka; q->c = kc;'))
  sg=', '.join(('u16 ' if o in 'cd' else 'u32 ')+o for o in perm); ar=', '.join('k.'+o for o in perm)
  z=s.replace(m,re.sub(r'\(volatile Sq\* q, .*?\)','(volatile Sq* q, %s)'%sg,m)).replace(cl[0],' put(q, %s);'%ar).replace('{ Pk k; fn_00b5ccb4(x, o, &k);','{ volatile Pk k; fn_00b5ccb4(x, o, (Pk*)&k);'); V.append(z)
r,D=bat.score('00b02e4c',V,fl=['-O2']); o=sorted(zip(r,range(len(r)))); print(o[:8]); bat.show('00b02e4c',D[o[0][1]],800)
if o[0][0]<12: open(S+('/keep/hz_00b02e4c.cpp' if o[0][0] else '/gm/u2_00b02e4c.cpp'),'w').write(V[o[0][1]])
