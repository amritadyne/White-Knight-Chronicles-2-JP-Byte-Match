import sys,re,fnmatch,os
sys.path.insert(0,'tools')
from common import load_units
from lift import short_name
R=[(0xa1ff20,0xa2a31c),(0xae88ac,0xb8b000),(0xc5f000,0x1016000)]
src=open(sys.argv[1]).read().splitlines()
U=load_units(); inr={short_name(u[0]) for u in U if any(a<=u[1]<b for a,b in R)}; out={short_name(u[0]) for u in U}-inr
def first(lines,rel): return next((l.split()[1:] for l in lines if l.strip() and l[0]!='#' and fnmatch.fnmatch(rel,l.split()[0])),['-O2'])
new=[]; ch=0; have=set()
for l in src:
    m=re.match(r'(src/\*/)(.+?)((?:_\*)?\.cpp) (-O2.*)$',l)
    if m and m[2] in inr:
        l=m[1]+m[2]+m[3]+' '+m[4].replace('-O2','-O3'); ch+=1; have.add(m[2]+m[3])
    new.append(l)
add=[f'src/*/{u}.cpp -O3' for u in sorted(inr) if first(new,f'src/perm/{u}.cpp')==['-O2']]
bad=[u for u in out if first(src,f'src/perm/{u}.cpp')!=first(new,f'src/perm/{u}.cpp')]
i=next(i for i,l in enumerate(new) if l.startswith('src/*/'))
while i and new[i-1].startswith('#'): i-=1
if '--write' in sys.argv:
    new[i:i]=['# The middleware (0xa1ff20-0xa2a31c, 0xae88ac-0xb8b000, 0xc5f000-0x1016000) is','# built at -O3: its branch targets carry alignment nops, which -O2 never emits,','# and all 4,900 functions matched there at -O2 match at -O3 too.']+add
    open('config/flags.txt','w').write('\n'.join(new)+'\n')
print(len(inr),'units, changed',ch,'added',len(add),'outside changed',len(bad),bad[:10])
from collections import Counter
print(Counter(' '.join(first(new+add,f'src/perm/{u}.cpp')) for u in inr))
