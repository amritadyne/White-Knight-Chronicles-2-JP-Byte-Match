# bbf.py: `(X >> N) & 0x1` is a one-bit `bool` field (rldicl N,63; cmpwi), read directly or through an inline
import re
from tailm import split
def lv(b,e):
    # start of the lvalue that ends at e
    i=e
    if b[i-1]==')':
        d=0
        while i>0:
            i-=1; d+=(b[i]==')')-(b[i]=='(')
            if d==0: break
        while i>0 and re.match(r'\w',b[i-1]): i-=1
        return i
    while i>0 and (re.match(r'[\w.]',b[i-1]) or b[i-2:i]=='->' or (b[i-1]=='-' and b[i]=='>')): i-=1
    return i
def forms(s):
    R=[]; pre,b,post,decl=split(s)
    M=[m for m in re.finditer(r' >> (\d+)\)( & 0x1\)|)',b) if m[2] or m[1] in('31','63')]
    if not M: return R
    for w,ut in (('32','u32'),('64','u64')):
        for how in ('d','i'):
            c=b; D=''; n=0; seen=set()
            for m in reversed(M):
                N=int(m[1]); i=lv(b,m.start()); x=b[i:m.start()]
                if x.startswith('(') and re.match(r'^\((FIELD|\w+->|\w+\.)',x) : x=x[1:-1]; 
                if not re.match(r'(FIELD\(u(32|16|8|64),|\w+(->|\.)\w)',x): continue
                f=re.match(r'FIELD\(u(\d+),',x); W=int(f[1]) if f else int(w)
                if N>=W: continue
                t='BB%d_%d'%(W,N)
                if t not in seen:
                    seen.add(t); D+='struct %s { %sbool f:1; %sint g() const { return f; } bool h() const { return f; } };\n'%(t,'u%d a:%d; '%(W,W-1-N) if W-1-N else '','u%d z:%d; '%(W,N) if N else '')
                y='((%s*)&%s)->%s'%(t,x,'f' if how=='d' else 'g()')
                j=i; k=m.end()
                # the opening parentheses belonging to the shift and the mask
                op=2 if m[2] else 1
                while op and j>0 and b[j-1]=='(': j-=1; op-=1
                if op: continue
                c=c[:j]+y+c[k:]; n+=1
            if n:
                i=pre.index('#include "wkc2.h"'); i=pre.index('\n',i)+1
                R.append(('bbf%s%s'%(w,how),pre[:i]+D+pre[i:]+c+post))
    return R
