# cut.py: calls with fewer arguments (the lifter passes leftover registers), when the draft loads argument registers the original does not
import re
from loops import bal
from arr import split
def callees(s):
    i=s.index('fn_@A('); i=s.rindex('\n',0,i); return s[:i],s[i:]
def cut(s,f,n):
    h,b=callees(s); m=re.search(r'\b%s\('%f,h)
    if not m: return None
    e=bal(h,m.end()-1); P=[x for x in split(h[m.end():e],(', ',)) if x!=',']
    if len(P)<=n: return None
    keep=len(P)-n; h2=h[:m.end()]+', '.join(P[:keep])+h[e:]
    if h2[h2.index(')',m.end())+1:].lstrip().startswith('{'): return None      # a stub with a body: its asm uses the arguments
    p=0
    while True:
        m=re.compile(r'\b%s\('%f).search(b,p)
        if not m: break
        e=bal(b,m.end()-1); Q=[x for x in split(b[m.end():e],(', ',)) if x!=',']
        if len(Q)!=len(P): return None
        if any(re.search(r'\b(fn|stub)_|\+\+|[^=!<>]=[^=]',q) for q in Q[keep:]): return None
        new=', '.join(Q[:keep]); b=b[:m.end()]+new+b[e:]; p=m.end()
    return h2+b
def forms(s,diff=None):
    if diff is not None:
        L=len(re.findall(r'(?m)^\*\s*\d+ (?:li|mr|clrldi|extsh|extsw|clrlwi|addi|lwz|lis) r(?:[4-9]|10),',diff)); R=len(re.findall(r'(?m)^\*.*\| (?:li|mr|clrldi|extsh|extsw|clrlwi|addi|lwz|lis) r(?:[4-9]|10),',diff))
        if R<=L: return []
    h,b=callees(s); F=[]
    for f in dict.fromkeys(re.findall(r'\b(fn_\w{8})\(',b)): F.append(f)
    O=[]
    for f in F[:14]:
        for n in (1,2,3):
            t=cut(s,f,n)
            if t: O.append(('cut%d_%s'%(n,f[3:]),t))
    return O
