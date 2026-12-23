import sys
s=open(sys.argv[1]).read(); d,a,kind,lo,hi,st=sys.argv[2:8]
i=s.index('#include "wkc2.h"')+18
for n in range(int(lo),int(hi),int(st)):
    p={'d':lambda k:f'extern int d_{k};\n','f':lambda k:f'static inline int q_{k}(int a) {{ return a + {k}; }}\n','t':lambda k:f'struct t_{k} {{ int a; int f() {{ return a; }} }};\n'}[kind]
    open(f'{d}/{a}_{kind}{n}.cpp','w').write(s[:i]+''.join(p(k) for k in range(n))+s[i:])
