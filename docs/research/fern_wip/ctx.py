# ctx.py FILE OUTDIR ADDR: context variants (dummy declarations, functions before/after)
import sys,re,random
s=open(sys.argv[1]).read(); d,a=sys.argv[2:4]; rng=random.Random(1)
i=s.index('extern "C" {\n\n') if 'extern "C" {\n\n' in s else s.rindex('extern "C"')
inc=s.index('#include "wkc2.h"')+len('#include "wkc2.h"')+1
W=lambda n,t:open(f'{d}/{a}_{n}.cpp','w').write(t)
W('base',s)
for n in (1,2,3,4,5,7,9,12,16,21,32,45,64,100,150,200,333,500):
    decl=''.join(f'extern int d_{k};\n' for k in range(n))
    W(f'd{n}',s[:inc]+decl+s[inc:]); W(f'e{n}',s[:i]+decl+s[i:])
    fn=''.join(f'static inline int q_{k}(int a) {{ return a + {k}; }}\n' for k in range(n))
    W(f'f{n}',s[:inc]+fn+s[inc:])
    g=''.join(f'int g_{k}(int a, int b) {{ int c = a; while (c < b) c += a; return c; }}\n' for k in range(min(n,60)))
    W(f'g{n}',s[:inc]+g+s[inc:]); W(f'h{n}',s+'\n'+g)
