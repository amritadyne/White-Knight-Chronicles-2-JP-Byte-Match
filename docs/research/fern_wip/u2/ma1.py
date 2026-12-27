from pad import *
import itertools
z=open(S+'/dl_ffi/dl.c').read(); i,j=cut(z,'00b9e8e8'); z=z[:j]
V=[];N=[]
def add(n,x):
  for q in (0,35):
    i,j=cut(x,'00b9e8e8'); V.append(x[:i]+''.join('extern int d%d;'%k for k in range(q))+'\n'+x[i:j]); N.append((n,q))
P='mspace msp, size_t bytes, void* mem, int op, void* old) {'
assert P in z
CALL='#define POSTACTION(M) fn_00b9d070(M, bytes, mem, 1, 0)'
print(CALL in z)
for t3,t5 in itertools.product(('void*','size_t'),('void*','size_t')):
    x=z.replace(P,'mspace msp, size_t bytes, %s mem, int op, %s old) {'%(t3,t5))
    c3='(size_t)' if t3=='size_t' else ''
    x=re.sub(r'#define POSTACTION\(M\) fn_00b9d070\(M, (\w+), (\(void\*\)-1|mem), (\d), (\w+)\)',lambda m:'#define POSTACTION(M) fn_00b9d070(M, %s, %s, %s, %s)'%(m[1],('(size_t)' if t3=='size_t' else '')+m[2],m[3],('(size_t)' if t5=='size_t' else '')+m[4]),x)
    x=x.replace('fn_00b9d070(m, 0, (void*)-1, 3, 0)','fn_00b9d070(m, 0, (%s)-1, 3, 0)'%t3)
    add((t3,t5),x)
r=gos('00b9e8e8',V,0); print([(s,s2,N[k]) for s,s2,k in r])
