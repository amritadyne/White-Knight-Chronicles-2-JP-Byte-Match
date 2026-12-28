exec(open('build/menu/handrun.py').read())
import re,itertools
def st(n,sig,ret='void'):
    ps=', '.join('%s p%d'%(t,i) for i,t in enumerate(sig)); cl=', '.join('"%s"(p%d)'%('f' if t=='float' else 'r',i) for i,t in enumerate(sig))
    return 'extern "C" static %s __attribute__((noinline)) stub_%s(%s) { %s }\n'%(ret,n,ps,'__asm__ volatile ("" : : %s);'%cl if ret=='void' else '%s r; __asm__ volatile ("" : "=r"(r) : %s); return r;'%(ret,cl))
def alt(x):
    # @{a@|b@} alternatives -> all combinations
    P=re.split(r'(@\{.*?@\})',x,flags=re.S); C=[p[2:-2].split('@|') if p.startswith('@{') else [p] for p in P]
    for k,c in enumerate(itertools.product(*C)): yield k,''.join(c)
def T(a,head,fn,flags=('-O2',)):
    O=[]
    for fl in flags:
        for k,x in alt(head+'\n\x02'+fn):
            h,f=x.split('\n\x02'); O.append(('%s#%d'%(fl[4:],k),'// for: %s\n// flags: %s\n//BODY\n// game\n#include "wkc2.h"\n%s\nextern "C" {\n%s\n}\n'%(a,fl,h,f)))
    go(a,O[:int(os.environ.get('MX','400'))])
import os
A=('-O2','-O2 -fno-tree-pre','-O2 -fno-reorder-blocks','-O2 -fno-tree-dominator-opts','-O2 -fno-ivopts','-O2 -fno-tree-sink','-O2 -fno-strict-aliasing','-O2 -fno-tree-ter','-O2 -fno-tree-loop-optimize','-O2 -fno-loop-optimize','-O2 -fno-gcse')
