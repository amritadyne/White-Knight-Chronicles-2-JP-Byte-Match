# ssa.py: GCC sorts the operands of + * == & | ^ by the age of the values (SSA version), not by the source:
# a parameter copied first thing is older than any load; an operand put in a local before the statement is older than the other
import re
from loops import bal
from tailm import split
OPS=re.compile(r'\b(add|fadds|fadd|fmuls|fmul|mullw|mulld|cmpw|cmplw|cmpd|cmpld|xor|and|or|fcmpu)\s+(?:cr\d,)?([rf]\d+),([rf]\d+)(?:,([rf]\d+))?')
def swapped(d):
    L=[];R=[]
    for l in d.split('\n'):
        if l[:1]!='*' or '|' not in l: continue
        a,b=l[1:].split('|',1)
        for x,o in ((a,L),(b,R)):
            m=OPS.search(x)
            if m: o.append(m[1])
    return set(L)&set(R)
def stmt_start(b,k):
    d=0
    while k>0:
        c=b[k-1]
        if c==')': d+=1
        elif c=='(' : d-=1
        elif c in ';{}' and d<=0: break
        k-=1
    return k
def forms(s,d=None):
    if d is not None and not swapped(d): return []
    R=[]; i=s.index('fn_@A('); o=s.index('(',i); e=bal(s,o); q=s.index('{',e)+1; h,b=s[:q],s[q:]
    P=[p.strip() for p in s[o+1:e].split(',')]; pre,_,_,decl=split(s); n0=len(pre)
    done=[]
    for p in P:
        m=re.match(r'(.*?[\s*])(\w+)$',p)
        if not m or not re.search(r'\b%s\b'%m[2],b): continue
        v,ty=m[2],m[1].strip()
        x=re.sub(r'\b%s\b'%v,'q%s_'%v,s[n0:]); y=re.sub(r'\b%s\b'%v,'q%s_'%v,s[q:n0]); R.append(('cp_'+v,h+' %s q%s_ = %s;'%(ty,v,v)+y+x)); done.append((v,ty))
        R.append(('cu_'+v,h+' %s q%s_ = %s; '%(ty,v,v)+b.replace(b,b) if False else h+' %s q%s_ = %s;'%(ty,v,v)+y+re.sub(r'\b%s\b'%v,'q%s_'%v,s[n0:],count=1) if False else ''))
    R=[r for r in R if r[1]]
    if len(done)>1:
        x=s[q:]; c=''
        for v,ty in done: x=re.sub(r'\b%s\b'%v,'q%s_'%v,x); c+=' %s q%s_ = %s;'%(ty,v,v)
        R.append(('cp_all',h+c+x)); c=''.join(' %s q%s_ = %s;'%(ty,v,v) for v,ty in done[::-1]); R.append(('cp_rev',h+c+x))
    # operands into locals before the statement
    B=s[n0:]; c=0
    for m in re.finditer(r' (\+|\*|==|!=|&|\||\^|<|>|<=|>=) ',B):
        if c>=16: break
        k=m.start()
        # left operand
        j=k; dd=0
        while j>0:
            ch=B[j-1]
            if ch in ')]': dd+=1
            elif ch in '([':
                if dd==0: break
                dd-=1
            elif dd==0 and ch in ' ,;': break
            j-=1
        l=m.end(); dd=0
        while l<len(B):
            ch=B[l]
            if ch in '([': dd+=1
            elif ch in ')]':
                if dd==0: break
                dd-=1
            elif dd==0 and ch in ' ,;': break
            l+=1
        A,C=B[j:k],B[m.end():l]; st=stmt_start(B,j)
        if re.match(r'\s*for \(|\s*else',B[st:]): continue
        if re.search(r'&&|\|\|',B[st:j]): continue
        for z,(E,x0,x1) in enumerate(((A,j,k),(C,m.end(),l))):
            if not E or re.fullmatch(r'[-\w.]+',E) or re.search(r'\+\+|[^=!<>]=[^=]|\b(fn|stub)_',E) or E.count('(')!=E.count(')'): continue
            c+=1; R.append(('h%s%d'%('lr'[z],c),pre+B[:st]+' __typeof__(%s) hq%d_ = %s;'%(E,c,E)+B[st:x0]+'hq%d_'%c+B[x1:]))
    return R
