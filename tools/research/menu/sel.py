# sel.py: if/else that only picks a value: default first, or a ternary; zero tests written as comparisons
import re
from tailm import stm,ifparts,neg,split
from shp import inner
from loops import bal
def sel(P,decl,cont=None):
    for i,x in enumerate(P):
        q=ifparts(x)
        if q and q[2] is not None:
            C,A,B=q; a=stm(A); b=stm(B)
            if a and b:
                m=re.match(r'([\w>.-]+) = (.*);$',a[-1]); n=re.match(r'([\w>.-]+) = (.*);$',b[-1])
                if m and n and m[1]==n[1]:
                    v=m[1]; E,F=P[:i],P[i+1:]; ca=not re.search(r'\w\(.*\(.*\)|vf\d|fn_|stub_',m[2]) or 'fn_' not in m[2] and 'stub_' not in m[2] and 'vf' not in m[2]; cb='fn_' not in n[2] and 'stub_' not in n[2] and 'vf' not in n[2]
                    if len(b)==1 and cb and not re.search(r'\b%s\b'%re.escape(v),C+A[:A.rindex(a[-1])]): yield 'defB',' '.join(E+['%s = %s; if (%s) { %s }'%(v,n[2],C,A)]+F)
                    if len(a)==1 and ca and not re.search(r'\b%s\b'%re.escape(v),C+B[:B.rindex(b[-1])]): yield 'defA',' '.join(E+['%s = %s; if (%s) { %s }'%(v,m[2],neg(C),B)]+F)
                    if len(a)==1 and len(b)==1:
                        yield 'tern',' '.join(E+['%s = %s ? %s : %s;'%(v,C if re.fullmatch(r'[^&|]*',C) else '(%s)'%C,m[2],n[2])]+F)
                        yield 'tern2',' '.join(E+['%s = (%s) ? %s : %s;'%(v,neg(C),n[2],m[2])]+F)
                    # the picked value tested right away: write the use in both branches
                    if F and len(re.findall(r'\b%s\b'%re.escape(v),' '.join(F)))==len(re.findall(r'\b%s\b'%re.escape(v),F[0])) and F[0].endswith(';') and len(F[0])<200:
                        yield 'push',' '.join(E+['if (%s) { %s %s } else { %s %s }'%(C,A,F[0],B,F[0])]+F[1:])
        yield from inner(P,i,x,q,decl,cont,sel)
def zt(b):
    # (x + -1) >> 63 on an unsigned small x is x == 0
    n=0; p=0
    while True:
        m=re.compile(r'\+ -1\)\) >> 63\)|\+ -1\)\)? >> 63\)?').search(b,p)
        if not m: return b,n
        e=b.index(')',m.start()+4) if False else None
        # walk back to the '(' that opens the whole shift
        k=m.start(); d=0; o=k
        while o>0:
            o-=1; d+=(b[o]==')')-(b[o]=='(')
            if d==-1: break
        inn=b[o+1:m.start()].strip(); q=o; f=m.start()+4
        while b[f]==')' :
            # widen while it is only a cast around
            r=re.search(r'(?:\((?:unsigned long long|long long|u64|s64|u32|int)\)|u64|s64|u32|int)?$',b[:q])
            f+=1; q=r.start()
            if b[q-1:q]!='(' : break
            q-=1
        t=re.match(r'\s*>> 63',b[f:]) 
        if not t: p=m.end(); continue
        x=re.fullmatch(r'(?:\((?:long long|int|s64)\))*(.*)',inn)[1]
        y=re.fullmatch(r'\(\((?:u8|u16|u32)\)\((.*) \^ (0x[0-9a-f]+|\d+)\)\)',x) or re.fullmatch(r'\((.*) \^ (0x[0-9a-f]+|\d+)\)',x)
        w='((%s) == %s)'%(y[1],y[2]) if y and y[1].count('(')==y[1].count(')') else '((%s) == 0)'%x
        b=b[:q]+w+b[f+t.end():]; n+=1; p=q+len(w)
def forms(s):
    R=[]; pre,b,post,decl=split(s); P=stm(b); al=None
    for n,t in sel(P,decl):
        R.append(('%s#%d'%(n,len(R)),pre+t+post))
        if len(R)>=28: break
    for k in ('defB','defA','tern'):
        t=b; c=0
        for _ in range(12):
            y=next((u for n,u in sel(stm(t),decl) if n==k),None)
            if not y: break
            t=y; c+=1
        if c>1: R.append((k+'all',pre+t+post))
    try:
        t,n=zt(b)
        if n: R.append(('zt',pre+t+post))
    except (IndexError,ValueError): pass
    return R
